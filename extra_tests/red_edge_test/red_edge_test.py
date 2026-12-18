"""Pre-specified red-edge test for red blotch in white grapes (README.md): fit, score, null, then write the reports."""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import make_results as MR  # noqa: E402  the same panels and resamples as RESULTS.md
from helpers.log import get_logger  # noqa: E402
from helpers.logreg import fit_with_validation  # noqa: E402
from helpers.pca_common import get_device, snv  # noqa: E402
from helpers.report_tables import FOLDS as FOLD_NAMES, cell as fmt, table  # noqa: E402
from helpers.scoring import auc, balanced_accuracy_multiclass  # noqa: E402
from scoring import all_metrics, METRICS  # noqa: E402  the disease folder's yes/no metrics (path set by make_results)

disease_lr = MR.disease_lr
EDGE_PCA_NM = (680.0, 750.0)      # SNV slice for the 2 principal components
ONE_BAND_NM = (680.0, 730.0)      # where the secondary model may pick its band
N_PCS, N_NULL, NULL_SEED = 2, 1000, 0
INDICES = ("REP", "NDRE", "R750/R705")
# (variety, task, role): the primary test, then the two controls fixed in README.md
RUNS = [("Chardonnay", "red_blotch", "primary"), ("Vidal", "red_blotch", "secondary (other white variety)"),
        ("Chardonnay", "leafroll", "negative control")]
TASK_WORD = {"red_blotch": "Red blotch", "leafroll": "Leafroll"}


# --------------------------------------------------------------------------
# Features
# --------------------------------------------------------------------------
def band(w: np.ndarray, nm: float) -> int:
    """Index of the band nearest a wavelength (the rule of the old model_search/build_features.py)."""
    return int(np.abs(w - nm).argmin())


def red_edge_indices(R: np.ndarray, w: np.ndarray) -> np.ndarray:
    """REP, NDRE and R750/R705 from raw leaf-mean reflectance.

    All three are ratios of reflectances, so scaling a leaf's whole spectrum (brightness) leaves them unchanged.
    REP is the four-point linear interpolation of the red-edge inflection.

    :param R: Raw leaf-mean reflectance, shape (n, 204).
    :param w: Band centres in nm, shape (204,).
    :return: Shape (n, 3), columns in INDICES order.
    """
    def r(nm: float) -> np.ndarray:
        return R[:, band(w, nm)]
    rep = 700 + 40 * ((r(670) + r(780)) / 2 - r(700)) / np.maximum(r(740) - r(700), 1e-4)
    ndre = (r(790) - r(720)) / (r(790) + r(720))
    return np.stack([rep, ndre, r(750) / r(705)], 1)


def edge_pcs(S: np.ndarray, w: np.ndarray, tr: np.ndarray, device: torch.device) -> np.ndarray:
    """The first N_PCS principal components of the SNV spectrum's 680–750 nm slice, fitted on training leaves only.

    :param S: SNV leaf means over all 204 bands, shape (n, 204).
    :param tr: Training leaf indices (the PCA sees nothing else).
    :return: Scores of every leaf, shape (n, N_PCS).
    """
    cols = (w >= EDGE_PCA_NM[0]) & (w <= EDGE_PCA_NM[1])
    Z = torch.tensor(S[:, cols], dtype=torch.float64, device=device)
    mu = Z[tr].mean(0)
    _u, _s, v = torch.linalg.svd(Z[tr] - mu, full_matrices=False)
    return ((Z - mu) @ v[:N_PCS].T).cpu().numpy()


def std_diff(x: np.ndarray, y: np.ndarray) -> float:
    """Standardised difference infected − healthy (Cohen's d with the pooled SD)."""
    a, b = x[y == 1], x[y == 0]
    sd = np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))
    return float((a.mean() - b.mean()) / sd)


# --------------------------------------------------------------------------
# Models on the row folds
# --------------------------------------------------------------------------
@dataclass
class Fit:
    """Out-of-fold predictions of one recipe on one variety and task, and what each fold chose."""

    p: np.ndarray          # P(positive) per leaf of the variety, length n
    picked_nm: list        # secondary model: the band each fold picked; [] otherwise


def primary(idx3: np.ndarray, S: np.ndarray, w: np.ndarray, y: np.ndarray, fold: np.ndarray,
            device: torch.device) -> Fit:
    """The fixed 5-feature model: 3 red-edge indices + 2 in-fold PCs, the repo's logistic regression."""
    p = np.zeros(len(y))
    for k in range(5):
        tr, va, te = disease_lr.fold_split(fold, k)
        X = np.hstack([idx3, edge_pcs(S, w, tr, device)])
        _C, model = fit_with_validation(X, y, tr, va)
        p[te] = model.predict_proba(X[te])[:, 1]
    return Fit(p, [])


def one_band(S: np.ndarray, w: np.ndarray, y: np.ndarray, fold: np.ndarray) -> Fit:
    """Secondary: per fold, the 680–730 nm SNV band with the largest |infected − healthy| on the training rows."""
    cand = np.flatnonzero((w >= ONE_BAND_NM[0]) & (w <= ONE_BAND_NM[1]))
    p, picked = np.zeros(len(y)), []
    for k in range(5):
        tr, va, te = disease_lr.fold_split(fold, k)
        j = cand[np.argmax([abs(std_diff(S[tr, c], y[tr])) for c in cand])]
        picked.append(float(w[j]))
        _C, model = fit_with_validation(S[:, [j]], y, tr, va)
        p[te] = model.predict_proba(S[te][:, [j]])[:, 1]
    return Fit(p, picked)


def shuffle_null(idx3: np.ndarray, S: np.ndarray, w: np.ndarray, y: np.ndarray, fold: np.ndarray,
                 device: torch.device) -> np.ndarray:
    """Balanced accuracy of the whole primary pipeline on N_NULL label shuffles within each row (seeded)."""
    rng = np.random.default_rng(NULL_SEED)
    out = np.empty(N_NULL)
    for i in range(N_NULL):
        ys = y.copy()
        for k in range(5):
            m = np.flatnonzero(fold == k)
            ys[m] = rng.permutation(y[m])
        p = primary(idx3, S, w, ys, fold, device).p
        out[i] = balanced_accuracy_multiclass(torch.tensor(p >= 0.5, device=device).long(),
                                              torch.tensor(ys, device=device), 2).item()
    return out


# --------------------------------------------------------------------------
# One variety and task: fit, score, directions
# --------------------------------------------------------------------------
@dataclass
class Result:
    """Everything the reports need for one (variety, task)."""

    variety: str
    task: str
    role: str
    panel: MR.Panel
    y: np.ndarray
    fold: np.ndarray
    preds: dict            # {model name: P(positive) per leaf}
    scores: dict           # {model name: MR.Score}
    picked_nm: list
    train_d: np.ndarray    # (5 folds, 3 indices) infected − healthy on the training rows
    test_d: np.ndarray     # (5 rows, 3 indices) on each test row
    null: np.ndarray | None


PRIMARY, SECONDARY, BASE = "red-edge model (5 features)", "one band, chosen on training rows", \
    "logistic regression, 204 bands"


def run_one(variety: str, task: str, role: str, meta998, w: np.ndarray, R998: np.ndarray,
            device: torch.device, with_null: bool) -> Result:
    """Fit the frozen recipes on one variety and task and score them on the RESULTS.md resamples."""
    meta = disease_lr.load_meta(variety)
    keep = meta998.variety.eq(variety).to_numpy()
    R = R998[keep]
    S = snv(torch.tensor(R, dtype=torch.float64, device=device)).cpu().numpy()   # leaf mean, then SNV over 204
    y, fold = disease_lr.task_labels(meta, task), disease_lr.fold_of(meta)
    idx3 = red_edge_indices(R, w)
    fits = {PRIMARY: primary(idx3, S, w, y, fold, device), SECONDARY: one_band(S, w, y, fold)}
    base = disease_lr.run_baselines(meta, disease_lr.load_features(variety, device, "all"), [task])[task]
    preds = {PRIMARY: fits[PRIMARY].p, SECONDARY: fits[SECONDARY].p, BASE: base}
    # the same leaves, order, labels and groups as RESULTS.md's task, so the same 2000 resamples
    panel = MR.panel_of(np.flatnonzero(keep), disease_lr.task_labels(meta998, task),
                        disease_lr.row_groups(meta998), 2, device)
    scores = {name: MR.score_with_interval(panel, p[None]) for name, p in preds.items()}
    train_d = np.array([[std_diff(idx3[disease_lr.fold_split(fold, k)[0], j], y[disease_lr.fold_split(fold, k)[0]])
                         for j in range(3)] for k in range(5)])
    test_d = np.array([[std_diff(idx3[fold == k, j], y[fold == k]) for j in range(3)] for k in range(5)])
    null = shuffle_null(idx3, S, w, y, fold, device) if with_null else None
    return Result(variety, task, role, panel, y, fold, preds, scores, fits[SECONDARY].picked_nm, train_d, test_d, null)


def per_row(r: Result, p: np.ndarray, device: torch.device) -> list[tuple[float, float]]:
    """(balanced accuracy, AUC) on each test row alone."""
    out = []
    for k in range(5):
        m = r.fold == k
        yt, pt = torch.tensor(r.y[m], device=device), torch.tensor(p[m], dtype=torch.float64, device=device)
        out.append((balanced_accuracy_multiclass((pt >= 0.5).long(), yt, 2).item(), auc(pt, yt).item()))
    return out


def decision(r: Result, rows: list, vidal: Result) -> tuple[str, list[str]]:
    """The README's pre-set reading of the primary result, with each criterion checked."""
    s, base = r.scores[PRIMARY], r.scores[BASE]
    p_null = (int((r.null >= s.ba).sum()) + 1) / (len(r.null) + 1)
    diff = MR.compare(s, base, "ba")
    checks = {
        "BA interval excludes 0.5": s.ba_ci[0] > 0.5,
        f"shuffle p < 0.05 (p = {p_null:.3f})": p_null < 0.05,
        "predicted direction (< 0) on the training rows of every fold, all 3 indices": bool((r.train_d < 0).all()),
        f"test-row AUC > 0.5 on at least 4 of 5 rows ({sum(a > 0.5 for _b, a in rows)} of 5)":
            sum(a > 0.5 for _b, a in rows) >= 4,
        "Vidal's training-row differences go the same way (all < 0)": bool((vidal.train_d < 0).all()),
    }
    lines = [f"- {'✓' if ok else '✗'} {name}" for name, ok in checks.items()]
    lines.append(f"- paired BA difference against the 204-band model: {diff.value:+.3f} "
                 f"[{diff.ci[0]:+.3f}, {diff.ci[1]:+.3f}]")
    direction_ok = bool((r.train_d < 0).all())
    if all(checks.values()):
        verdict = "Signal holds"
    elif s.ba_ci[0] > 0.5 and diff.ci[0] <= 0 <= diff.ci[1]:
        verdict = "Red edge is enough"
    elif s.ba > 0.5 and direction_ok:
        verdict = "Too small to tell"
    else:
        verdict = "No signal"
    return verdict, lines


# --------------------------------------------------------------------------
# Reports
# --------------------------------------------------------------------------
def score_row(name: str, sc: MR.Score) -> list[str]:
    return [name, fmt(sc.ba, sc.ba_ci), fmt(sc.ap, sc.ap_ci), fmt(sc.auc, sc.auc_ci)]


def final_report(results: list[Result], w: np.ndarray, device: torch.device) -> str:
    """final_report.md: the decision first, then each run's scores, rows and directions."""
    main, vidal = results[0], results[1]
    rows_main = per_row(main, main.preds[PRIMARY], device)
    verdict, checks = decision(main, rows_main, vidal)
    centres = {nm: float(w[band(w, nm)]) for nm in (670, 700, 705, 720, 740, 750, 780, 790)}
    lines = ["# Red-edge test for red blotch in white grapes: results", "",
             "Extra analysis, kept apart from the main results; the plan, fixed before running, is in "
             "[README.md](README.md). Every score is on field rows the model never trained on (5 folds, one row "
             "each); brackets are 95% intervals from the same 2000 resamples as [RESULTS.md](../RESULTS.md). "
             "Chance: BA 0.5, AUC 0.5, AUPRC the share of infected leaves.", "",
             f"## Decision (primary: Chardonnay red blotch): **{verdict}**", "", *checks, "",
             "Band centres used for the indices (nm): " + ", ".join(f"R{k} → {v:.1f}" for k, v in centres.items())
             + ".", ""]
    for r in results:
        pos = int(r.y.sum())
        lines += [f"## {TASK_WORD[r.task]}, {r.variety} ({pos} + / {len(r.y) - pos} −): {r.role}", "",
                  *table(["model", "bal. acc. [95% CI]", "AUPRC [95% CI]", "AUC [95% CI]"],
                         [["*chance*", "0.500", f"{pos / len(r.y):.3f}", "0.500"],
                          *(score_row(n, r.scores[n]) for n in (PRIMARY, SECONDARY, BASE))]), ""]
        if r.null is not None:
            p_null = (int((r.null >= r.scores[PRIMARY].ba).sum()) + 1) / (len(r.null) + 1)
            lines += [f"Shuffle null ({N_NULL} shuffles within rows, whole pipeline rerun): BA median "
                      f"{np.median(r.null):.3f}, 95th percentile {np.quantile(r.null, 0.95):.3f}; the real "
                      f"{r.scores[PRIMARY].ba:.3f} gives p = {p_null:.3f}.", ""]
        rows = {n: per_row(r, r.preds[n], device) for n in (PRIMARY, SECONDARY, BASE)}
        lines += ["Each test row alone, BA · AUC:", "",
                  *table(["model", *FOLD_NAMES], [[n, *(f"{b:.3f} · {a:.3f}" for b, a in v)] for n, v in rows.items()]),
                  "", f"Band the secondary model picked on each fold's training rows (nm): "
                  + ", ".join(f"{x:.1f}" for x in r.picked_nm) + ".", "",
                  "Infected − healthy, standardised (Cohen's d; predicted < 0 for red blotch in white grapes):", "",
                  *table(["index", *(f"train, {f}" for f in FOLD_NAMES), *(f"test row {f}" for f in FOLD_NAMES)],
                         [[ix, *(f"{r.train_d[k, j]:+.2f}" for k in range(5)), *(f"{r.test_d[k, j]:+.2f}" for k in range(5))]
                          for j, ix in enumerate(INDICES)]), ""]
    return "\n".join(lines)


def metrics_report(results: list[Result]) -> str:
    """metrics.md: every yes/no metric with its interval, then the confusion counts, for every model and run."""
    lines = ["# Red-edge test: every metric", "", "Same leaves, folds and resamples as [final_report.md](final_report.md). "
             "Sensitivity = recall on infected leaves; a leaf is called infected at P ≥ 0.5.", ""]
    for r in results:
        lines += [f"## {TASK_WORD[r.task]}, {r.variety}: {r.role}", ""]
        body, counts = [], []
        for n, p in r.preds.items():
            m = all_metrics(torch.tensor(p, dtype=torch.float64, device=r.panel.y.device), r.panel.y.double(), r.panel.w)
            body.append([n, *(fmt(m[k], m[k + "_ci95"]) for k in METRICS)])
            counts.append([n, *(f"{m[k]:.0f}" for k in ("tp", "fn", "fp", "tn"))])
        lines += [*table(["model", *METRICS], body), "", *table(["model", "TP", "FN", "FP", "TN"], counts), ""]
    return "\n".join(lines)


def main() -> None:
    """Fit and score the primary run (with its null) and the two controls, then write both reports."""
    log = get_logger("red_edge_test")
    device = get_device()
    meta998, w, R998, _glint = MR.load_dataset()
    results = [run_one(v, t, role, meta998, np.asarray(w), np.asarray(R998), device, with_null=(i == 0))
               for i, (v, t, role) in enumerate(RUNS)]
    base = results[0].scores[BASE]
    log.info("check: 204-band LR on Chardonnay red blotch BA %.3f AUPRC %.3f (RESULTS.md: 0.597, 0.467)", base.ba, base.ap)
    (HERE / "final_report.md").write_text(final_report(results, np.asarray(w), device))
    (HERE / "metrics.md").write_text(metrics_report(results))
    log.info("[saved] extra_tests/red_edge_test/final_report.md and metrics.md")


if __name__ == "__main__":
    main()
