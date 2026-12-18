"""Pre-specified test of Sawyer et al.'s 586 / 596 nm bands in Baco (README.md): fit, score, null, then write the reports."""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (ROOT, HERE.parent / "red_edge_test"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
import make_results as MR  # noqa: E402  the same resampling as RESULTS.md
from helpers.log import get_logger  # noqa: E402
from helpers.logreg import fit_with_validation  # noqa: E402
from helpers.pca_common import get_device, snv  # noqa: E402
from helpers.report_tables import FOLDS as FOLD_NAMES, cell as fmt, table  # noqa: E402
from red_edge_test import band, per_row, std_diff  # noqa: E402  shared helpers of the companion test
from scoring import METRICS, all_metrics  # noqa: E402  the disease folder's yes/no metrics

disease_lr = MR.disease_lr
VARIETY = "Baco"
BANDS_NM = (586.0, 596.0)       # Sawyer et al. 2023, pre-symptomatic random-forest importance
N_NULL, NULL_SEED = 1000, 0
TASKS = [("any", "Any virus vs healthy", "primary"), ("red_blotch", "Red blotch", "secondary"),
         ("leafroll", "Leafroll", "secondary")]
SNV_MODEL, RAW_MODEL, BASE = "SNV, 586 + 596 nm", "raw reflectance, 586 + 596 nm", "logistic regression, 204 bands"


@dataclass
class Result:
    """Everything the reports need for one task."""

    task: str
    title: str
    role: str
    panel: MR.Panel
    y: np.ndarray
    fold: np.ndarray
    preds: dict           # {model name: P(positive) per leaf}
    scores: dict          # {model name: MR.Score}
    train_d: np.ndarray   # (5 folds, 2 bands) infected − healthy, SNV, training rows
    test_d: np.ndarray    # (5 rows, 2 bands) on each test row
    null: np.ndarray | None


def two_band_model(F: np.ndarray, y: np.ndarray, fold: np.ndarray) -> np.ndarray:
    """Out-of-fold P(infected) from the repo's logistic regression on the two band features."""
    p = np.zeros(len(y))
    for k in range(5):
        tr, va, te = disease_lr.fold_split(fold, k)
        _C, model = fit_with_validation(F, y, tr, va)
        p[te] = model.predict_proba(F[te])[:, 1]
    return p


def shuffle_null(F: np.ndarray, y: np.ndarray, fold: np.ndarray, device: torch.device) -> np.ndarray:
    """Balanced accuracy of the whole primary pipeline on N_NULL label shuffles within each row (seeded)."""
    from helpers.scoring import balanced_accuracy_multiclass
    rng = np.random.default_rng(NULL_SEED)
    out = np.empty(N_NULL)
    for i in range(N_NULL):
        ys = y.copy()
        for k in range(5):
            m = np.flatnonzero(fold == k)
            ys[m] = rng.permutation(y[m])
        p = two_band_model(F, ys, fold)
        out[i] = balanced_accuracy_multiclass(torch.tensor(p >= 0.5, device=device).long(),
                                              torch.tensor(ys, device=device), 2).item()
    return out


def run_task(task: str, title: str, role: str, meta998, w: np.ndarray, R998: np.ndarray,
             device: torch.device) -> Result:
    """Fit the two-band models and the 204-band baseline on Baco for one task and score them."""
    meta = disease_lr.load_meta(VARIETY)
    keep = meta998.variety.eq(VARIETY).to_numpy()
    R = R998[keep]
    S = snv(torch.tensor(R, dtype=torch.float64, device=device)).cpu().numpy()   # leaf mean, then SNV over 204
    cols = [band(w, nm) for nm in BANDS_NM]
    y, fold = disease_lr.task_labels(meta, task), disease_lr.fold_of(meta)
    preds = {SNV_MODEL: two_band_model(S[:, cols], y, fold), RAW_MODEL: two_band_model(R[:, cols], y, fold),
             BASE: disease_lr.run_baselines(meta, disease_lr.load_features(VARIETY, device, "all"), [task])[task]}
    panel = MR.panel_of(np.flatnonzero(keep), disease_lr.task_labels(meta998, task),
                        disease_lr.row_groups(meta998), 2, device)
    scores = {n: MR.score_with_interval(panel, p[None]) for n, p in preds.items()}
    train_d = np.array([[std_diff(S[disease_lr.fold_split(fold, k)[0], c], y[disease_lr.fold_split(fold, k)[0]])
                         for c in cols] for k in range(5)])
    test_d = np.array([[std_diff(S[fold == k, c], y[fold == k]) for c in cols] for k in range(5)])
    null = shuffle_null(S[:, cols], y, fold, device) if role == "primary" else None
    return Result(task, title, role, panel, y, fold, preds, scores, train_d, test_d, null)


def decision(r: Result, rows: list) -> tuple[str, list[str]]:
    """The README's pre-set reading of the primary result, each criterion checked."""
    s = r.scores[SNV_MODEL]
    p_null = (int((r.null >= s.ba).sum()) + 1) / (len(r.null) + 1)
    same_sign = all(len(set(np.sign(r.train_d[:, j]))) == 1 for j in range(2))
    n_auc = sum(a > 0.5 for _b, a in rows)
    checks = {"BA interval excludes 0.5": s.ba_ci[0] > 0.5,
              f"shuffle p < 0.05 (p = {p_null:.3f})": p_null < 0.05,
              "each band has the same sign on every fold's training rows": same_sign,
              f"test-row AUC > 0.5 on at least 4 of 5 rows ({n_auc} of 5)": n_auc >= 4}
    if all(checks.values()):
        verdict = "Signal holds"
    elif same_sign and s.ba_ci[0] <= 0.5 and s.ba > 0.5:
        verdict = "Too small to tell"
    else:
        verdict = "Does not transfer"
    return verdict, [f"- {'✓' if ok else '✗'} {n}" for n, ok in checks.items()]


def final_report(results: list[Result], w: np.ndarray, device: torch.device) -> str:
    """final_report.md: the decision, then each task's scores, rows and band differences."""
    main = results[0]
    verdict, checks = decision(main, per_row(main, main.preds[SNV_MODEL], device))
    centres = ", ".join(f"{nm:.0f} → {w[band(w, nm)]:.1f}" for nm in BANDS_NM)
    lines = ["# Sawyer's yellow bands in Baco: results", "",
             "Extra analysis, kept apart from the main results; the plan, fixed before running, is in "
             "[README.md](README.md). Scores are on field rows the model never trained on; brackets are 95% "
             "intervals from 2000 resamples of leaves within row × class. Chance: BA 0.5, AUC 0.5, AUPRC the "
             "share of infected leaves.", "",
             f"## Decision (primary: any virus vs healthy, SNV bands): **{verdict}**", "", *checks, "",
             f"Band centres used (nm): {centres}.", ""]
    for r in results:
        pos = int(r.y.sum())
        rows = {n: per_row(r, r.preds[n], device) for n in r.preds}
        agree = [int(np.sign(r.test_d[k, j]) == np.sign(np.median(r.train_d[:, j]))) for j in range(2) for k in range(5)]
        lines += [f"## {r.title}, Baco ({pos} + / {len(r.y) - pos} −): {r.role}", "",
                  *table(["model", "bal. acc. [95% CI]", "AUPRC [95% CI]", "AUC [95% CI]"],
                         [["*chance*", "0.500", f"{pos / len(r.y):.3f}", "0.500"],
                          *([n, fmt(s.ba, s.ba_ci), fmt(s.ap, s.ap_ci), fmt(s.auc, s.auc_ci)]
                            for n, s in r.scores.items())]), ""]
        if r.null is not None:
            p_null = (int((r.null >= r.scores[SNV_MODEL].ba).sum()) + 1) / (len(r.null) + 1)
            lines += [f"Shuffle null ({N_NULL} shuffles within rows, whole pipeline rerun): BA median "
                      f"{np.median(r.null):.3f}, 95th percentile {np.quantile(r.null, 0.95):.3f}; the real "
                      f"{r.scores[SNV_MODEL].ba:.3f} gives p = {p_null:.3f}.", ""]
        lines += ["Each test row alone, BA · AUC (R1 has 3 healthy leaves):", "",
                  *table(["model", *FOLD_NAMES], [[n, *(f"{b:.3f} · {a:.3f}" for b, a in v)] for n, v in rows.items()]),
                  "", f"Infected − healthy, SNV, standardised (Cohen's d); test rows with the training rows' sign: "
                  f"{sum(agree)} of 10:", "",
                  *table(["band", *(f"train, {f}" for f in FOLD_NAMES), *(f"test row {f}" for f in FOLD_NAMES)],
                         [[f"{nm:.0f} nm", *(f"{r.train_d[k, j]:+.2f}" for k in range(5)),
                           *(f"{r.test_d[k, j]:+.2f}" for k in range(5))] for j, nm in enumerate(BANDS_NM)]), ""]
    return "\n".join(lines)


def metrics_report(results: list[Result]) -> str:
    """metrics.md: every yes/no metric with its interval, then the confusion counts."""
    lines = ["# Sawyer's yellow bands in Baco: every metric", "",
             "Same leaves, folds and resamples as [final_report.md](final_report.md). A leaf is called infected at "
             "P ≥ 0.5.", ""]
    for r in results:
        body, counts = [], []
        for n, p in r.preds.items():
            m = all_metrics(torch.tensor(p, dtype=torch.float64, device=r.panel.y.device), r.panel.y.double(), r.panel.w)
            body.append([n, *(fmt(m[k], m[k + "_ci95"]) for k in METRICS)])
            counts.append([n, *(f"{m[k]:.0f}" for k in ("tp", "fn", "fp", "tn"))])
        lines += [f"## {r.title}, Baco: {r.role}", "", *table(["model", *METRICS], body), "",
                  *table(["model", "TP", "FN", "FP", "TN"], counts), ""]
    return "\n".join(lines)


def main() -> None:
    """Fit and score the three tasks (null on the primary), then write both reports."""
    log = get_logger("sawyer_bands_test")
    device = get_device()
    meta998, w, R998, _glint = MR.load_dataset()
    w, R998 = np.asarray(w), np.asarray(R998)
    results = [run_task(t, title, role, meta998, w, R998, device) for t, title, role in TASKS]
    log.info("check: 204-band LR on Baco red blotch BA %.3f, leafroll BA %.3f (repo: 0.548, 0.438)",
             results[1].scores[BASE].ba, results[2].scores[BASE].ba)
    (HERE / "final_report.md").write_text(final_report(results, w, device))
    (HERE / "metrics.md").write_text(metrics_report(results))
    log.info("[saved] extra_tests/sawyer_bands_test/final_report.md and metrics.md")


if __name__ == "__main__":
    main()
