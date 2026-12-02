"""Score the variety CNNs (each backbone and pooling that has runs) against each other and logistic regression."""
from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402
from sklearn.metrics import balanced_accuracy_score  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from run_experiments import RESULTS, ROWS, SEEDS, VARIETIES, run_name  # noqa: E402  (also sets sys.path)
from helpers.backbones import DEFAULT_BACKBONE, LABEL  # noqa: E402
from helpers.data import load_leaf_sizes  # noqa: E402
from logistic_regression import (BANDS, INK, MUTED, get_device, get_logger, load_features,  # noqa: E402
                                 plot_confusion, row_cv)
from logistic_regression import Config as LRConfig  # noqa: E402
from helpers.report_tables import BASELINE  # noqa: E402
from model import SECOND_BACKBONE  # noqa: E402
from scoring import evaluate, row_weights  # noqa: E402
from helpers.scoring import balanced_accuracy_multiclass  # noqa: E402

FIG = HERE / "figures"
BAND_COLOR = {"all": "#2a78d6", "rgb": "#eb6834"}
CNN = f"{LABEL[DEFAULT_BACKBONE]}, mean pool"   # "CNN, mean pool", as in every earlier report
POOLINGS = ("mean", "attention")
GRID = "#e1e0d9"


def load_ensemble(run: str, n: int) -> tuple[np.ndarray, np.ndarray]:
    """Collect one run's test probabilities and average them over the seeds.

    n: the number of leaves. s: the number of seeds.

    :param run: Results folder name, all or rgb.
    :type run: str
    :param n: Number of leaves.
    :type n: int
    :return: Ensemble probabilities (n, 4) and per-seed probabilities (s, n, 4).
    :rtype: tuple
    """
    P = np.full((len(SEEDS), n, 4), np.nan)
    for s in SEEDS:
        for k in range(5):
            f = np.load(RESULTS / run / f"seed{s}" / f"fold{k}.npz")
            P[s, f["test_idx"]] = f["prob"]
    assert not np.isnan(P).any(), f"missing folds for {run}"
    return P.mean(0), P


def leaf_size_control(device: torch.device) -> float:
    """Score logistic regression on leaf size alone: how far could leaf size carry a CNN?

    n: the number of leaves.

    :param device: Where the bootstrap runs.
    :type device: torch.device
    :return: Balanced accuracy.
    :rtype: float
    """
    meta, sizes = load_leaf_sizes()
    y = meta.variety.map({v: k for k, v in enumerate(VARIETIES)}).to_numpy()
    rows = meta.row.to_numpy().astype(str)
    P, _folds = row_cv(sizes, y, rows)
    return evaluate(y, P, rows, device)["balanced_accuracy"]


def paired_delta(y: np.ndarray, pred_a: np.ndarray, pred_b: np.ndarray, rows: np.ndarray,
                 device: torch.device) -> list[float]:
    """Balanced accuracy of A minus B with a 95% interval, on the shared row × variety resamples.

    n: the number of leaves.

    :param y: True variety codes, length n.
    :type y: np.ndarray
    :param pred_a: Predictions of A, length n.
    :type pred_a: np.ndarray
    :param pred_b: Predictions of B, length n.
    :type pred_b: np.ndarray
    :param rows: Field row per leaf, length n.
    :type rows: np.ndarray
    :param device: Where the resampling runs.
    :type device: torch.device
    :return: Difference, lower bound, upper bound.
    :rtype: list[float]
    """
    w = row_weights(y, rows, device)
    yt = torch.tensor(y, device=device)
    a, b = torch.tensor(pred_a, device=device), torch.tensor(pred_b, device=device)
    k = len(VARIETIES)
    diff = balanced_accuracy_multiclass(a, yt, k, w) - balanced_accuracy_multiclass(b, yt, k, w)
    q = torch.quantile(diff, torch.tensor([0.025, 0.975], device=device, dtype=torch.float64)).tolist()
    return [(balanced_accuracy_multiclass(a, yt, k) - balanced_accuracy_multiclass(b, yt, k)).item(), *q]


def score_run(run: str, y: np.ndarray, rows: np.ndarray, device: torch.device) -> dict:
    """Score one run: its 5-seed ensemble, each seed and each row.

    n: the number of leaves.

    :param run: Results folder name, all or rgb.
    :type run: str
    :param y: True variety codes, length n.
    :type y: np.ndarray
    :param rows: Field row per leaf, length n.
    :type rows: np.ndarray
    :param device: Where the bootstrap runs.
    :type device: torch.device
    :return: Output of evaluate, plus seed_scores, per_row and median_best_epoch.
    :rtype: dict
    """
    ens, seeds = load_ensemble(run, len(y))
    m = evaluate(y, ens, rows, device)
    m["seed_scores"] = [evaluate(y, p, rows, device)["balanced_accuracy"] for p in seeds]
    m["per_row"] = {r: balanced_accuracy_score(y[rows == r], ens[rows == r].argmax(1)) for r in ROWS}
    m["median_best_epoch"] = float(np.median([np.load(RESULTS / run / f"seed{s}" / f"fold{k}.npz")["best_epoch"]
                                              for s in SEEDS for k in range(5)]))
    return m


def compute(device: torch.device, augment: bool = True) -> dict:
    """Score the CNN on each input and its logistic-regression partner, with paired differences.

    :param device: Where the bootstrap runs.
    :type device: torch.device
    :param augment: Score the CNN runs trained with rotations and flips (the default), or those without.
    :type augment: bool
    :return: {"cnns": {model name: per input}, "lr": per input, "vs_lr": {model name: CNN − LR per input},
        "deltas": {model name: 204 bands − RGB}, "pool_deltas": {backbone label: attention − mean per input},
        "runs": {model name: (backbone, pooling)}}. The default CNN with mean pooling is always there; every
        other backbone (SECOND_BACKBONE) and pooling joins when it has runs on both inputs.
    :rtype: dict
    """
    runs = {}
    for backbone in [DEFAULT_BACKBONE] + ([SECOND_BACKBONE] if SECOND_BACKBONE else []):
        for pooling in POOLINGS:
            name = f"{LABEL[backbone]}, {pooling} pool"
            if name == CNN or all((RESULTS / run_name(b, augment, backbone, pooling)).exists() for b in BANDS):
                runs[name] = (backbone, pooling)
    out = {"cnns": {name: {} for name in runs}, "lr": {}, "runs": runs}
    for b in BANDS:
        d = load_features(LRConfig(b), device)
        y, rows = d["y"], d["rows"]
        P, folds = row_cv(d["X"], y, rows)
        out["lr"][b] = {**evaluate(y, P, rows, device), "per_row": {r: f["test_balanced_accuracy"] for r, f in folds.items()}}
        for name, (backbone, pooling) in runs.items():
            out["cnns"][name][b] = score_run(run_name(b, augment, backbone, pooling), y, rows, device)
    lr = out["lr"]
    out["vs_lr"] = {name: {b: paired_delta(y, c[b]["pred"], lr[b]["pred"], rows, device) for b in BANDS}
                    for name, c in out["cnns"].items()}
    out["deltas"] = {name: paired_delta(y, c["all"]["pred"], c["rgb"]["pred"], rows, device) for name, c in out["cnns"].items()}
    out["deltas"][BASELINE] = paired_delta(y, lr["all"]["pred"], lr["rgb"]["pred"], rows, device)
    # Attention against mean pooling of the same backbone, on the same input and resampled leaves.
    out["pool_deltas"] = {}
    for backbone in dict.fromkeys(bb for bb, _ in runs.values()):   # in run order, so the table order is fixed
        att, mean = f"{LABEL[backbone]}, attention pool", f"{LABEL[backbone]}, mean pool"
        if att in runs and mean in runs:
            c = out["cnns"]
            out["pool_deltas"][LABEL[backbone]] = {b: paired_delta(y, c[att][b]["pred"], c[mean][b]["pred"], rows, device)
                                                   for b in BANDS}
    return out


def plot_scores(r: dict, path: Path) -> None:
    """Dot plot: each model's balanced accuracy with its interval, coloured by input bands.

    :param r: Output of :func:`compute`.
    :type r: dict
    :param path: Output file.
    :type path: Path
    """
    # Each row is (label, 204-band result, RGB result).
    groups = [(name, c["all"], c["rgb"]) for name, c in r["cnns"].items()]
    groups.append(("Logistic regression", r["lr"]["all"], r["lr"]["rgb"]))
    fig, ax = plt.subplots(figsize=(9, 1.3 + 0.65 * len(groups)))
    for i, (_label, a, b) in enumerate(groups):
        for off, m, bands in ((-0.14, a, "all"), (0.14, b, "rgb")):
            lo, hi = m["balanced_accuracy_ci95"]
            ax.plot([lo, hi], [i + off] * 2, color=BAND_COLOR[bands], lw=2, solid_capstyle="round")
            ax.plot(m["balanced_accuracy"], i + off, "o", ms=8, color=BAND_COLOR[bands], mec="white", mew=1.5,
                    label={"all": "204 bands", "rgb": "RGB (3 bands)"}[bands] if i == 0 else None)
    ax.axvline(0.25, color=MUTED, lw=1, ls="--")
    ax.set_yticks(range(len(groups)), [g[0] for g in groups], color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0.2, 1.0)
    ax.set_xlabel("balanced accuracy, held-out rows (dashed = chance)", color=MUTED)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="x", colors=MUTED)
    ax.tick_params(axis="y", length=0)
    ax.legend(frameon=False, loc="lower left", labelcolor=INK)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def write_outputs(r: dict, augment: bool = True) -> str:
    """Draw the figures (_no_augmentation suffix for those runs).

    Since 2026-12-02 every run folder's final_report.md and metrics.md come from report_runs.py at the repo
    root (one scoring for all reports and RESULTS.md); this script draws the figures only.

    :param r: Output of :func:`compute`.
    :type r: dict
    :param augment: Whether the CNN runs were trained with rotations and flips.
    :type augment: bool
    :return: Where the figures went.
    :rtype: str
    """
    suffix = "" if augment else "_no_augmentation"
    FIG.mkdir(exist_ok=True)
    plot_scores(r, FIG / f"scores{suffix}.png")
    for name, m in r["cnns"][CNN].items():
        plot_confusion(m["confusion"], SimpleNamespace(name=name), m["balanced_accuracy"],
                       FIG / f"confusion_{name}{suffix}.png")
    return f"figures/scores{suffix}.png and figures/confusion_*{suffix}.png"


def main() -> None:
    """Load every run → metrics → write files."""
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--no-augmentation", action="store_true",
                    help="report the runs from run_experiments.py --no-augmentation")
    args = ap.parse_args()
    log = get_logger("variety_cnn_report")
    device = get_device()
    augment = not args.no_augmentation
    md = write_outputs({**compute(device, augment), "leaf_size": leaf_size_control(device)}, augment)
    log.info("[saved] %s", md)


if __name__ == "__main__":
    main()
