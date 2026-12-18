"""Pooled red blotch: does the variety plus per-variety red-edge features beat the variety-only rule (README.md)?"""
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
import make_results as MR  # noqa: E402  the same panels and resamples as RESULTS.md
from helpers.log import get_logger  # noqa: E402
from helpers.logreg import fit_with_validation  # noqa: E402
from helpers.pca_common import VARIETIES, get_device  # noqa: E402
from helpers.report_tables import FOLDS as FOLD_NAMES, cell as fmt, table  # noqa: E402
from helpers.scoring import balanced_accuracy_multiclass  # noqa: E402
from red_edge_test import red_edge_indices  # noqa: E402  REP, NDRE, R750/R705
from scoring import METRICS, all_metrics  # noqa: E402

disease_lr = MR.disease_lr
TASK = "red_blotch"
N_NULL, NULL_SEED = 1000, 0
# (leaf set, title, role): the primary set, then the descriptive one
SETS = [("all", "all 998 leaves", "primary"), ("baco_chardonnay_vidal", "Baco + Chardonnay + Vidal", "secondary")]
PRIMARY, VARIETY_LR, RULE = "variety + red-edge (16 features)", "variety-only logistic regression", MR.RULE


def features(meta, R: np.ndarray, w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Variety indicators (4), and the same plus each red-edge index times each indicator (16)."""
    onehot = np.stack([(meta.variety.to_numpy() == v).astype(float) for v in VARIETIES], 1)
    idx3 = red_edge_indices(R, w)
    inter = np.concatenate([idx3 * onehot[:, [j]] for j in range(len(VARIETIES))], 1)
    return onehot, np.hstack([onehot, inter])


def out_of_fold(X: np.ndarray, y: np.ndarray, fold: np.ndarray, keep: np.ndarray) -> np.ndarray:
    """Out-of-fold P(red blotch) from the repo's logistic regression."""
    p = np.zeros(len(y))
    for k in range(5):
        tr, va, te = disease_lr.fold_split(fold, k, keep)
        _C, model = fit_with_validation(X, y, tr, va)
        p[te] = model.predict_proba(X[te])[:, 1]
    return p


def shuffle_null(X, y, fold, keep, variety, device) -> np.ndarray:
    """BA of the primary pipeline with labels shuffled within each variety × row (keeps each variety's rate)."""
    rng = np.random.default_rng(NULL_SEED)
    out = np.empty(N_NULL)
    cells = [np.flatnonzero((fold == k) & (variety == v)) for k in range(5) for v in np.unique(variety)]
    for i in range(N_NULL):
        ys = y.copy()
        for c in cells:
            ys[c] = rng.permutation(y[c])
        p = out_of_fold(X, ys, fold, keep)
        out[i] = balanced_accuracy_multiclass(torch.tensor(p[keep] >= 0.5, device=device).long(),
                                              torch.tensor(ys[keep], device=device), 2).item()
    return out


@dataclass
class Result:
    """Everything the reports need for one leaf set."""

    title: str
    role: str
    panel: MR.Panel
    y: np.ndarray
    fold: np.ndarray
    variety: np.ndarray
    preds: dict
    scores: dict
    null: np.ndarray | None


def run_set(source: str, title: str, role: str, meta998, w, R998, device) -> Result:
    """Fit the primary and the variety-only model on one leaf set and score them with the rule."""
    meta = disease_lr.load_meta(source)
    to998 = MR.positions(meta998, meta)
    y, fold = disease_lr.task_labels(meta, TASK), disease_lr.fold_of(meta)
    keep = disease_lr.usable_leaves(meta, y)
    onehot, X = features(meta, R998[to998], w)
    preds = {PRIMARY: out_of_fold(X, y, fold, keep), VARIETY_LR: out_of_fold(onehot, y, fold, keep),
             RULE: MR.variety_rule(meta, TASK)}
    panel = MR.panel_of(to998, disease_lr.task_labels(meta998, TASK), disease_lr.row_groups(meta998), 2, device)
    scores = {n: MR.score_with_interval(panel, p[None]) for n, p in preds.items()}
    null = shuffle_null(X, y, fold, keep, meta.variety.to_numpy(), device) if role == "primary" else None
    return Result(title, role, panel, y, fold, meta.variety.to_numpy(), preds, scores, null)


def sub_ba(y: np.ndarray, p: np.ndarray) -> str:
    """Balanced accuracy on a subset, or "–" where one class is missing (e.g. one variety)."""
    if len(np.unique(y)) < 2:
        return "–"
    return f"{(((p >= 0.5) & (y == 1)).sum() / (y == 1).sum() + ((p < 0.5) & (y == 0)).sum() / (y == 0).sum()) / 2:.3f}"


def decision(r: Result) -> tuple[str, list[str]]:
    """The README's pre-set reading of the primary result."""
    s = r.scores[PRIMARY]
    vs_rule, vs_var = MR.compare(s, r.scores[RULE], "ba"), MR.compare(s, r.scores[VARIETY_LR], "ba")
    p_null = (int((r.null >= s.ba).sum()) + 1) / (len(r.null) + 1)
    lines = [f"- BA − rule: {vs_rule.value:+.3f} [{vs_rule.ci[0]:+.3f}, {vs_rule.ci[1]:+.3f}]",
             f"- BA − variety-only logistic regression: {vs_var.value:+.3f} [{vs_var.ci[0]:+.3f}, {vs_var.ci[1]:+.3f}]",
             f"- shuffle p = {p_null:.3f}"]
    for m in ("ap", "auc"):
        d = MR.compare(s, r.scores[RULE], m)
        lines.append(f"- {'AUPRC' if m == 'ap' else 'AUC'} − rule (descriptive): {d.value:+.3f} "
                     f"[{d.ci[0]:+.3f}, {d.ci[1]:+.3f}]")
    if vs_rule.ci[0] > 0 and p_null < 0.05:
        verdict = "Beats the rule"
    elif vs_var.ci[0] > 0 and p_null < 0.05:
        verdict = "Adds over variety, not over the rule"
    else:
        verdict = "No gain"
    return verdict, lines


def final_report(results: list[Result]) -> str:
    """final_report.md: the decision, then each set's scores, rows and varieties."""
    verdict, lines_d = decision(results[0])
    lines = ["# Pooled red blotch: the variety rule plus red-edge features: results", "",
             "Extra analysis, kept apart from the main results; the plan, fixed before running, is in "
             "[README.md](README.md). Scores are on field rows the model never trained on; brackets are 95% "
             "intervals from the same 2000 resamples as [RESULTS.md](../RESULTS.md).", "",
             f"## Decision (primary: all 998 leaves): **{verdict}**", "", *lines_d, ""]
    for r in results:
        pos = int(r.y.sum())
        lines += [f"## Red blotch, {r.title} ({pos} + / {len(r.y) - pos} −): {r.role}", "",
                  *table(["model", "bal. acc. [95% CI]", "AUPRC [95% CI]", "AUC [95% CI]"],
                         [["*chance*", "0.500", f"{pos / len(r.y):.3f}", "0.500"],
                          *([n, fmt(s.ba, s.ba_ci), fmt(s.ap, s.ap_ci), fmt(s.auc, s.auc_ci)]
                            for n, s in r.scores.items())]), ""]
        if r.null is not None:
            p_null = (int((r.null >= r.scores[PRIMARY].ba).sum()) + 1) / (len(r.null) + 1)
            lines += [f"Shuffle null ({N_NULL} shuffles within variety × row, whole pipeline rerun): BA median "
                      f"{np.median(r.null):.3f}, 95th percentile {np.quantile(r.null, 0.95):.3f}; the real "
                      f"{r.scores[PRIMARY].ba:.3f} gives p = {p_null:.3f}.", ""]
        vs = sorted(set(r.variety))
        lines += ["Each test row alone, BA:", "",
                  *table(["model", *FOLD_NAMES], [[n, *(sub_ba(r.y[r.fold == k], p[r.fold == k]) for k in range(5))]
                                                  for n, p in r.preds.items()]), "",
                  "Within each variety, BA (the rule and the variety-only model give every leaf of a variety the same "
                  "score, so they sit at exactly 0.500 here):", "",
                  *table(["model", *vs], [[n, *(sub_ba(r.y[r.variety == v], p[r.variety == v]) for v in vs)]
                                          for n, p in r.preds.items()]), ""]
    return "\n".join(lines)


def metrics_report(results: list[Result]) -> str:
    """metrics.md: every yes/no metric with its interval, then the confusion counts."""
    lines = ["# Pooled red blotch, rule plus red edge: every metric", "",
             "Same leaves, folds and resamples as [final_report.md](final_report.md). A leaf is called infected at "
             "P ≥ 0.5.", ""]
    for r in results:
        body, counts = [], []
        for n, p in r.preds.items():
            m = all_metrics(torch.tensor(p, dtype=torch.float64, device=r.panel.y.device), r.panel.y.double(), r.panel.w)
            body.append([n, *(fmt(m[k], m[k + "_ci95"]) for k in METRICS)])
            counts.append([n, *(f"{m[k]:.0f}" for k in ("tp", "fn", "fp", "tn"))])
        lines += [f"## Red blotch, {r.title}: {r.role}", "", *table(["model", *METRICS], body), "",
                  *table(["model", "TP", "FN", "FP", "TN"], counts), ""]
    return "\n".join(lines)


def main() -> None:
    """Fit and score both leaf sets (null on the primary), then write both reports."""
    log = get_logger("rule_plus_red_edge")
    device = get_device()
    meta998, w, R998, _glint = MR.load_dataset()
    w, R998 = np.asarray(w), np.asarray(R998)
    results = [run_set(s, t, role, meta998, w, R998, device) for s, t, role in SETS]
    r = results[0].scores[RULE]
    log.info("check: rule on all 998 BA %.3f AUPRC %.3f (RESULTS.md: 0.706, 0.853)", r.ba, r.ap)
    (HERE / "final_report.md").write_text(final_report(results))
    (HERE / "metrics.md").write_text(metrics_report(results))
    log.info("[saved] extra_tests/rule_plus_red_edge/final_report.md and metrics.md")


if __name__ == "__main__":
    main()
