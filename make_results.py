"""Shared scoring library for the results pages: tasks, panels and resamples, loaders and scores.

report_runs.py (set 1) and tuning_grid/score_grid.py (set 2) import it, so a number is the same on every page.
It built COMPARISONS.md (the planned paired comparisons) until 2026-12-08, when that page was removed.
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent
DISEASE_LR = ROOT / "disease_classification" / "logistic_regression"
for p in (ROOT, DISEASE_LR):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
from helpers.backbones import LABEL  # noqa: E402
from helpers.data import load_dataset, load_leaf_features  # noqa: E402
from helpers.logreg import fit_with_validation  # noqa: E402
from helpers.pca_common import VARIETIES  # noqa: E402
from helpers.report_tables import BASELINE  # noqa: E402
from helpers.scoring import (auc, average_precision, balanced_accuracy_multiclass, bootstrap_weights,  # noqa: E402
                             macro_auc, macro_average_precision)
# The disease folder's module: task labels, the leaves each task uses, the folds and the LR baseline.
# Only this one category's module is imported: the variety folder has modules of the same names.
import logistic_regression as disease_lr  # noqa: E402

assert Path(disease_lr.__file__).resolve().parent == DISEASE_LR, f"wrong module: {disease_lr.__file__}"

VARIETY_CNN = ROOT / "variety_classification" / "cnn" / "results"
DISEASE_CNN = ROOT / "disease_classification" / "cnn" / "results"
WITHIN_CNN = ROOT / "disease_classification" / "within_variety_disease_cnn" / "results"
MOO = ROOT / "moo_single_task_learning" / "results"

SEEDS, FOLDS = (0, 1, 2, 3, 4), range(5)
N_LEAVES = 998
BANDS = ("all", "rgb")
BANDS_NAME = {"all": "204 bands", "rgb": "RGB"}
NETWORKS = ("small_cnn", "small_resnet")
OPTIMIZERS = {"adamw": "AdamW", "sgd": "SGD"}
METHODS = {"ls": "LS", "mgda": "MGDA", "mgda_gn": "MGDA-GN", "mgda_ln": "MGDA-LN", "mgda_lgn": "MGDA-LGN",
           "svdpga": "SVD-PGA", "osnmfpga": "OSNMF-PGA", "upgrad": "UPGrad"}
# The six heads of the MOO network (moo_single_task_learning/run_moo.py HEADS, CHECKPOINTS).
MOO_CHECKPOINTS = {"variety": [0, 1, 2, 3], "red_blotch": [4], "leafroll": [5], "all": [0, 1, 2, 3, 4, 5]}
BCV = ("Baco", "Chardonnay", "Vidal")
WITHIN = BCV
RULE = "variety-only rule"
TASK_NAME = {"leafroll": "Leafroll", "red_blotch": "Red blotch"}


def cnn_name(backbone: str, pooling: str) -> str:
    """Report name of a single-task CNN, e.g. "CNN + ECA, mean pool" (as in the per-folder reports)."""
    return f"{LABEL[backbone]}, {pooling} pool"


def moo_name(network: str, optimizer: str, method: str) -> str:
    """Report name of a six-head model, e.g. "six-head CNN, AdamW, LS"."""
    return f"six-head {LABEL[network]}, {OPTIMIZERS[optimizer]}, {METHODS[method]}"


# --------------------------------------------------------------------------
# Scored sets and scores
# --------------------------------------------------------------------------
@dataclass
class Panel:
    """One scored set of leaves: every model scored on it shares its resamples, so differences are paired.

    n: leaves scored. B: resamples.
    """

    idx: np.ndarray        # (n,) positions in the 998-leaf order of helpers.data.load_dataset
    y: torch.Tensor        # (n,) class 0..K-1 (0/1 for a disease)
    n_classes: int         # K
    w: torch.Tensor        # (B, n) resampling counts from helpers.scoring.bootstrap_weights


@dataclass
class Score:
    """One model on one panel: each seed scored alone on all its test leaves, then the mean and SD over seeds.

    Since 2026-12-17 (the supervisor's choice) pages and paper show mean ± SD over the 5 training seeds instead of
    the seed ensemble with a 95% bootstrap interval. The SD is the sample SD (ddof 1); it is NaN for a single fit
    (logistic regression, the variety-only rule), which has no seeds.
    """

    ba: float
    ba_sd: float
    auc: float
    auc_sd: float
    seeds: dict[str, np.ndarray]       # {"ba", "auc", "ap"}: score of each seed alone (one value for a single fit)
    ap: float = float("nan")           # AUPRC (average precision), added 2026-12-01
    ap_sd: float = float("nan")


def panel_of(idx: np.ndarray, y: np.ndarray, group: np.ndarray, n_classes: int, device: torch.device) -> Panel:
    """A scored set with its resamples: leaves drawn within each (group, class) cell, seeded.

    The same leaves in the same order with the same labels and groups always get the same resamples, so the
    LR intervals here equal the ones in the per-folder reports.
    """
    yt = torch.tensor(y[idx], dtype=torch.long, device=device)
    w = bootstrap_weights(yt, torch.tensor(group[idx], device=device))
    return Panel(idx=idx, y=yt, n_classes=n_classes, w=w)


def metric_triple(panel: Panel, P: torch.Tensor, w: torch.Tensor | None = None) -> tuple[torch.Tensor, ...]:
    """Balanced accuracy, AUC and AUPRC of predictions P on a panel (or on each resample, with w).

    A disease leaf is called positive at P ≥ 0.5; a variety leaf gets its most likely variety. Variety AUC and
    AUPRC are the means of the 4 one-vs-rest scores.

    :param P: P(positive), shape (n,), or class scores, shape (n, K).
    :return: Three tensors, shape () or (B,).
    """
    if panel.n_classes == 2:
        return (balanced_accuracy_multiclass((P >= 0.5).long(), panel.y, 2, w), auc(P, panel.y, w),
                average_precision(P, panel.y, w))
    return (balanced_accuracy_multiclass(P.argmax(-1), panel.y, panel.n_classes, w), macro_auc(P, panel.y, w),
            macro_average_precision(P, panel.y, w))


def score_model(panel: Panel, P_seeds: np.ndarray) -> Score:
    """Score each seed alone on all the panel's leaves, then take the mean and sample SD over seeds.

    :param P_seeds: Probabilities on the panel's leaves, shape (S, n) or (S, n, K); S = 1 for a single fit.
    """
    P = torch.tensor(P_seeds, dtype=torch.float64, device=panel.y.device)
    per_seed = torch.stack([torch.stack(metric_triple(panel, p)) for p in P])   # (S, 3): BA, AUC, AUPRC
    mean = per_seed.mean(0)
    sd = per_seed.std(0, correction=1) if len(P) > 1 else torch.full_like(mean, float("nan"))
    (ba, au, ap), (ba_sd, au_sd, ap_sd) = mean.tolist(), sd.tolist()
    return Score(ba=ba, ba_sd=ba_sd, auc=au, auc_sd=au_sd, ap=ap, ap_sd=ap_sd,
                 seeds={m: per_seed[:, i].cpu().numpy() for i, m in enumerate(("ba", "auc", "ap"))})



# --------------------------------------------------------------------------
# Intervals, kept for extra_tests/ only (single fits: no seeds to take an SD over; their reports are frozen)
# --------------------------------------------------------------------------
MIN_SEEDS = 4                                   # rule 2: A beats B in at least 4 of the 5 seeds


@dataclass
class IntervalScore:
    """One model on one panel: the seed ensemble's scores with 95% intervals, each seed's scores, the resamples.

    The pages used this until 2026-12-17; only extra_tests/ uses it now.
    """

    ba: float
    ba_ci: list[float]
    auc: float
    auc_ci: list[float]
    seeds: dict[str, np.ndarray]       # {"ba", "auc", "ap"}: score of each seed alone (one value for a single fit)
    boot: dict[str, torch.Tensor]      # {"ba", "auc", "ap"}: the ensemble's score in each resample, (B,)
    ap: float = float("nan")
    ap_ci: list[float] = field(default_factory=lambda: [float("nan")] * 2)


@dataclass
class Diff:
    """A − B for one score: the paired difference, its interval, the seed count and the mark."""

    value: float
    ci: list[float]
    wins: int          # seeds where A scores above B
    losses: int        # seeds where A scores below B
    seeded: bool       # False when both are single fits (rule 2 then reduces to the sign of the difference)
    mark: str          # "✓", "✗" or ""


def score_with_interval(panel: Panel, P_seeds: np.ndarray) -> IntervalScore:
    """Score one model's seed ensemble (the mean probability) with 95% bootstrap intervals, and each seed alone.

    :param P_seeds: Probabilities on the panel's leaves, shape (S, n) or (S, n, K); S = 1 for a single fit.
    """
    P = torch.tensor(P_seeds, dtype=torch.float64, device=panel.y.device)
    ens = P.mean(0)
    ba, au, ap = metric_triple(panel, ens)
    ba_boot, au_boot, ap_boot = metric_triple(panel, ens, panel.w)
    per_seed = [metric_triple(panel, p) for p in P]
    q = torch.tensor([0.025, 0.975], dtype=torch.float64, device=P.device)
    return IntervalScore(ba=ba.item(), ba_ci=torch.quantile(ba_boot, q).tolist(),
                         auc=au.item(), auc_ci=torch.quantile(au_boot, q).tolist(),
                         seeds={m: np.array([s[i].item() for s in per_seed]) for i, m in enumerate(("ba", "auc", "ap"))},
                         boot={"ba": ba_boot, "auc": au_boot, "ap": ap_boot},
                         ap=ap.item(), ap_ci=torch.quantile(ap_boot, q).tolist())


def compare(a: IntervalScore, b: IntervalScore, metric: str) -> Diff:
    """A − B with its paired 95% interval and the two-part mark of ANALYSIS_PLAN.md.

    ✓ when the interval is above 0 and A beats B in at least MIN_SEEDS seeds (seed s against seed s; a single
    fit is compared with every seed); ✗ the same way round. Tied seeds count for neither.
    """
    diff = a.boot[metric] - b.boot[metric]
    ci = torch.quantile(diff, torch.tensor([0.025, 0.975], dtype=torch.float64, device=diff.device)).tolist()
    value = getattr(a, metric) - getattr(b, metric)
    sa, sb = a.seeds[metric], b.seeds[metric]
    seeded = len(sa) > 1 or len(sb) > 1
    sa, sb = np.broadcast_arrays(sa, sb)
    wins, losses = int((sa > sb).sum()), int((sa < sb).sum())
    up = wins >= MIN_SEEDS if seeded else value > 0
    down = losses >= MIN_SEEDS if seeded else value < 0
    mark = "✓" if ci[0] > 0 and up else "✗" if ci[1] < 0 and down else ""
    return Diff(value=value, ci=ci, wins=wins, losses=losses, seeded=seeded, mark=mark)


def check_config(folder: Path, want: dict) -> None:
    """Stop if a results folder's config.json does not match the model the page puts it under."""
    cfg = json.loads((folder / "config.json").read_text())
    flat = {**cfg, **cfg.get("training", {}), **cfg.get("train_config", {})}
    flat.setdefault("pixel_norm", "snv")   # folders made before pixel_norm was recorded used SNV
    bad = {k: (flat.get(k), v) for k, v in want.items() if flat.get(k) != v}
    if bad:
        raise SystemExit(f"{folder}/config.json differs from what the page expects (have, want): {bad}")
    assert set(SEEDS) <= set(cfg["seeds"]), f"{folder}: seeds {cfg['seeds']}"


def leaf_table(source: str):
    """The leaf table a source's runs index: all998 runs use the full pool's ("all") order."""
    return disease_lr.load_meta("all" if source == "all998" else source)


def positions(meta998, meta) -> np.ndarray:
    """Position in the 998-leaf order of each leaf of a subset's leaf table."""
    pos = {p: i for i, p in enumerate(meta998.path)}
    return np.array([pos[p] for p in meta.path])


def variety_lr(meta998, bands: str) -> np.ndarray:
    """Logistic regression on the leaf features (helpers.logreg recipe), out of fold, (1, 998, 4)."""
    X = load_leaf_features(bands)
    y = meta998.variety.map(VARIETIES.index).to_numpy()
    fold = disease_lr.fold_of(meta998)
    P = np.full((N_LEAVES, len(VARIETIES)), np.nan)
    for k in FOLDS:
        tr, va, te = disease_lr.fold_split(fold, k)   # test Rk, validation R(k+1), train the other 3
        _C, model = fit_with_validation(X, y, tr, va)
        P[te] = model.predict_proba(X[te])
    return P[None]


def variety_rule(meta, task: str) -> np.ndarray:
    """P(positive) from a leaf's variety alone, out of fold, over meta's leaves (0 where the task leaves one out).

    For each fold, each variety's disease rate r on the 3 training rows, weighted like the CNN loss
    (positives × #neg / #pos): P = r·w / (r·w + 1 − r). It uses no spectrum; within one variety every leaf
    gets the same P, so it scores exactly chance there.
    """
    y = disease_lr.task_labels(meta, task)
    keep = disease_lr.usable_leaves(meta, y)
    fold, variety = disease_lr.fold_of(meta), meta.variety.to_numpy()
    p = np.zeros(len(y))
    for k in FOLDS:
        tr, _va, te = disease_lr.fold_split(fold, k, keep)
        w = (1 - y[tr]).sum() / y[tr].sum()
        for v in np.unique(variety[te]):
            r = y[tr][variety[tr] == v].mean()
            p[te[variety[te] == v]] = r * w / (r * w + 1 - r)
    return p


@dataclass(frozen=True)
class Setting:
    """One disease setting: which leaves the models trained on (source) and which leaves are scored."""

    task: str
    title: str
    source: str                 # a variety, "all", or "all998" (pooled leafroll with Cab Franc, run_pooled_998.py)
    scored: tuple[str, ...]     # varieties whose leaves are scored

    @property
    def pooled(self) -> bool:
        """True when the models saw several varieties."""
        return self.source not in WITHIN


# Pooled means all 998 leaves, trained and scored, for every model (the user's rule since 2026-12-08). Pooled
# leafroll keeps Cab Franc (1 leafroll leaf in 250), so its single-task runs come from run_pooled_998.py
# (results/all998...); the earlier 748-leaf runs (results/all..., Cab Franc left out) are no longer scored.
LEAFROLL_POOLED = Setting("leafroll", "pooled, all 998 leaves", "all998", tuple(VARIETIES))
RED_BLOTCH_ALL = Setting("red_blotch", "pooled, all 998 leaves", "all", tuple(VARIETIES))
# Red blotch without Cab Franc (trained on Baco + Chardonnay + Vidal, or the all-998 model scored on those three)
# was removed from the pages on 2026-12-08 at the user's request; its runs stay on disk.
SETTINGS = [*(Setting("leafroll", v, v, (v,)) for v in WITHIN), LEAFROLL_POOLED,
            *(Setting("red_blotch", v, v, (v,)) for v in WITHIN), RED_BLOTCH_ALL]


# The four MOO tasks: which heads, which checkpoint choice, which disease setting gives the panel and references.
MOO_TASKS = [
    ("variety", "Variety (4 classes), all 998 leaves", None),
    ("leafroll", "Leafroll, pooled, all 998 leaves", LEAFROLL_POOLED),
    ("red_blotch", "Red blotch, all 998 leaves", RED_BLOTCH_ALL),
]


def main() -> None:
    """COMPARISONS.md was removed on 2026-12-08 (the user's choice); this module is now the shared scoring library."""
    raise SystemExit("COMPARISONS.md was removed on 2026-12-08; the pages are built by report_runs.py and "
                     "tuning_grid/score_grid.py, which import this module for scoring.")


if __name__ == "__main__":
    main()
