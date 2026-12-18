"""Set 2 (RESULTS_TUNED.md): every method tuned per fold on its own validation row, from the saved predictions.

Single-task CNNs (variety and disease; 6 backbones x mean / attention pooling x 204 bands / RGB) choose among the
18 AdamW settings (grid.SETTINGS); six-head models (2 networks x AdamW / SGD x 8 aggregators x 204 / RGB) choose
the learning rate with weight decay and dropout fixed (grid.moo_sweep), on the summed loss of all six heads, and are
scored at that one checkpoint for every task. Each test fold takes the setting with the
lowest validation loss on its own validation row, the mean over the 5 seeds of each seed's lowest loss; the test
rows choose nothing. A method shows as pending until every setting it chooses from has all 5 seeds on all 5 folds.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
for p in (ROOT, HERE):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
import make_results as MR  # noqa: E402  (panels, scoring and loaders shared with the other pages)
import report_runs as RR  # noqa: E402  (RESULTS.md's tasks and references, so set 1 and set 2 agree)
from grid import PLAN, SETTINGS, SGD_SETTINGS, moo_sweep  # noqa: E402
from helpers.cnn_common import PIXEL_NORM  # noqa: E402
from helpers.log import get_logger  # noqa: E402
from helpers.pca_common import get_device  # noqa: E402

TUNED_OUT = ROOT / "RESULTS_TUNED.md"
BACKBONES = ("small_cnn", "small_resnet", "small_cnn_eca", "small_cnn_cbam", "small_resnet_eca", "small_resnet_cbam")
POOLINGS = ("mean", "attention")
ADAMW_NUMBERED = [PLAN, *[s for s in SETTINGS if s != PLAN]]   # setting 1 = the plan's, 2-18 = the grid (pages)
LEAVES_TAG = "_all998"   # six-head folders trained on all 998 leaves (run_moo.LEAVES_TAG)


@dataclass
class Cell:
    """One setting's out-of-fold run of one model."""

    prob: np.ndarray     # (5 seeds, 998[, K]) predictions, NaN where a leaf was not tested
    fold: np.ndarray     # (998,) the test fold of each leaf, -1 if never tested
    val: np.ndarray      # (5 folds,) the mean over the 5 seeds of each seed's lowest validation loss


@dataclass
class Tuned:
    """A tuned model: the setting each test fold chose and its predictions."""

    chosen: list         # (5 folds,) the chosen setting, (lr, weight decay, dropout)
    prob: np.ndarray     # (5 seeds, 998[, K]), each fold's leaves from the setting that fold chose


def setting_label(setting: tuple, optimizer: str = "adamw") -> str:
    """The setting's number on the pages' settings tables: "1"-"18" (AdamW) or "S1"-"S30" (SGD)."""
    if optimizer == "adamw":
        return str(ADAMW_NUMBERED.index(setting) + 1)
    return f"S{SGD_SETTINGS.index(setting) + 1}"


# --------------------------------------------------------------------------
# Folders, as the training scripts name them
# --------------------------------------------------------------------------
def grid_suffix(setting: tuple[float, float, float]) -> str:
    """Folder suffix of an AdamW setting: each value that differs from the plan's ("" for the plan's)."""
    lr, wd, do = setting
    return (("" if do == PLAN[2] else f"_dropout{do:g}") + ("" if lr == PLAN[0] else f"_lr{lr:g}")
            + ("" if wd == PLAN[1] else f"_wd{wd:g}"))


def variety_run(network: str, pooling: str, bands: str, setting: tuple) -> Path:
    """Folder holding seed<s>/fold<k>.npz of one variety CNN (variety run_experiments.run_name)."""
    return MR.VARIETY_CNN / (bands + grid_suffix(setting) + ("" if pooling == "mean" else f"_{pooling}")
                             + ("" if network == "small_cnn" else f"_{network}"))


def disease_run(source: str, task: str, network: str, pooling: str, bands: str, setting: tuple) -> Path:
    """Folder holding seed<s>/fold<k>.npz of one disease CNN (disease run_experiments.results_root).

    :param source: A variety, "all" (pooled red blotch) or "all998" (pooled leafroll on all 998 leaves).
    """
    root = MR.WITHIN_CNN if source in MR.WITHIN else MR.DISEASE_CNN
    name = (MR.disease_lr.results_name("all" if source == "all998" else source, bands) + grid_suffix(setting)
            + ("" if network == "small_cnn" else f"_{network}"))
    if source == "all998":
        name = "all998" + name[len("all"):]
    return root / name / "runs" / task / pooling


def moo_folder(network: str, optimizer: str, setting: tuple, bands: str = "all") -> Path:
    """Results folder of a six-head setting (run_moo.results_dir): all 998 leaves, *_all998."""
    lr, wd, do = setting
    if optimizer == "adamw":
        suffix = grid_suffix(setting)
    else:   # SGD: the rate is always in the name; weight decay 5e-4 and dropout 0.5 are not
        suffix = ("" if do == PLAN[2] else f"_dropout{do:g}") + f"_lr{lr:g}" + ("" if wd == 5e-4 else f"_wd{wd:g}")
    return MR.MOO / (f"{network}_{optimizer}" + ("_rgb" if bands == "rgb" else "") + suffix + LEAVES_TAG)


# --------------------------------------------------------------------------
# Reading the grid and choosing per fold
# --------------------------------------------------------------------------
def read_cell(run: Path, to998: np.ndarray, prob_key: str = "prob", val_key: str = "val_loss") -> Cell | None:
    """One setting's predictions and validation losses, 5 seeds x 5 folds; None if a file is missing.

    :param to998: Position in the 998-leaf order of each leaf the run's test_idx indexes.
    """
    files = {(s, k): run / f"seed{s}" / f"fold{k}.npz" for s in MR.SEEDS for k in MR.FOLDS}
    if not all(f.exists() for f in files.values()):
        return None
    prob, fold, val = None, np.full(MR.N_LEAVES, -1), np.zeros((len(MR.SEEDS), len(MR.FOLDS)))
    for (s, k), f in files.items():
        d = np.load(f)
        p = d[prob_key]
        if prob is None:
            prob = np.full((len(MR.SEEDS), MR.N_LEAVES, *p.shape[1:]), np.nan)
        leaves = to998[d["test_idx"]]
        prob[s, leaves] = p
        fold[leaves] = k
        v = np.asarray(d[val_key], dtype=float)   # per epoch; its minimum is the loss early stopping kept
        val[s, k] = np.nanmin(v) if np.isfinite(v).any() else np.inf   # a diverged run counts as the worst
    return Cell(prob=prob, fold=fold, val=val.mean(0))


def tune(cells: list[Cell], settings: list) -> Tuned:
    """Give each test fold the setting with the lowest validation loss on that fold's own validation row.

    Never averaged over folds: each row is another fold's validation row, so averaging would let a row's
    test leaves help choose the setting it is scored with. Ties keep the earlier setting.
    """
    fold = cells[0].fold
    assert all(np.array_equal(c.fold, fold) for c in cells), "settings tested different leaves per fold"
    val = np.array([c.val for c in cells])
    idx = np.where(np.isfinite(val), val, np.inf).argmin(0)
    prob = np.full_like(cells[0].prob, np.nan)
    for k in MR.FOLDS:
        prob[:, fold == k] = cells[idx[k]].prob[:, fold == k]
    return Tuned(chosen=[settings[i] for i in idx], prob=prob)


def tune_runs(runs: list[Path], settings: list, to998: np.ndarray, prob_key: str = "prob",
              val_key: str = "val_loss") -> Tuned | str:
    """Tune over one method's runs, one per setting; "pending (n of N settings)" until every one is complete."""
    cells = [read_cell(r, to998, prob_key, val_key) if r.exists() else None for r in runs]
    done = sum(c is not None for c in cells)
    if done < len(cells):
        return f"pending ({done} of {len(cells)} settings)"
    return tune(cells, settings)


def single_tuned(kind: str, network: str, pooling: str, bands: str, meta998, source: str = "",
                 task: str = "") -> Tuned | str:
    """One single-task CNN tuned over settings 1-18 (variety, or a disease source and task)."""
    if kind == "variety":
        runs = [variety_run(network, pooling, bands, s) for s in ADAMW_NUMBERED]
        to998 = np.arange(MR.N_LEAVES)
        for r, (lr, wd, do) in zip(runs, ADAMW_NUMBERED):
            if r.exists():
                MR.check_config(r, {"bands": bands, "backbone": network, "pooling": pooling,
                                    "pixel_norm": PIXEL_NORM[bands], "lr": lr, "weight_decay": wd, "dropout": do})
    else:
        runs = [disease_run(source, task, network, pooling, bands, s) for s in ADAMW_NUMBERED]
        to998 = MR.positions(meta998, MR.leaf_table(source))
        for r, (lr, wd, do) in zip(runs, ADAMW_NUMBERED):
            if r.exists():
                MR.check_config(r.parents[2], {"variety": "all" if source == "all998" else source, "bands": bands,
                                               "backbone": network, "pixel_norm": PIXEL_NORM[bands],
                                               "lr": lr, "weight_decay": wd, "dropout": do})
    return tune_runs(runs, ADAMW_NUMBERED, to998)


def moo_tuned(network: str, optimizer: str, method: str, checkpoint: str, bands: str, meta998) -> Tuned | str:
    """A six-head method tuned over the learning-rate sweep, for one checkpoint choice; P is (5, 998, 6)."""
    sweep = moo_sweep(optimizer)
    runs = [moo_folder(network, optimizer, s, bands) / method for s in sweep]
    return tune_runs(runs, sweep, np.arange(MR.N_LEAVES), f"prob_{checkpoint}", f"val_loss_{checkpoint}")


# --------------------------------------------------------------------------
# Set 2 rows for one task (shared with the category pages)
# --------------------------------------------------------------------------
def set2_rows(t, meta998, kinds=("variety", "disease", "moo")) -> list[tuple]:
    """Every method of the given kinds that set 2 scores on task t.

    :return: (kind, method name, bands, picks "F1 6; F2 11; ..." or "", Score or why it is not ready).
    """
    out = []
    s = t.setting
    single = "variety" if s is None else "disease"
    if single in kinds:
        for bands in MR.BANDS:
            for nw in BACKBONES:
                for pool in POOLINGS:
                    tu = (single_tuned("variety", nw, pool, bands, meta998) if s is None
                          else single_tuned("disease", nw, pool, bands, meta998, s.source, s.task))
                    out.append((single, MR.cnn_name(nw, pool), bands, *_scored(t, tu, None, "adamw")))
    if "moo" in kinds:
        cks = [ck for ck, _title, st in MR.MOO_TASKS if st is s]
        for ck in cks:
            heads = MR.MOO_CHECKPOINTS[ck]
            for bands in MR.BANDS:
                for opt in MR.OPTIMIZERS:
                    for nw in MR.NETWORKS:
                        for method in MR.METHODS:
                            tu = moo_tuned(nw, opt, method, "all", bands, meta998)   # one checkpoint for all tasks
                            out.append(("moo", MR.moo_name(nw, opt, method), bands, *_scored(t, tu, heads, opt)))
    return out


def _scored(t, tu: Tuned | str, heads: list | None, optimizer: str) -> tuple[str, object]:
    """The picks and the score of a tuned model on task t (or "" and why it is not ready)."""
    if isinstance(tu, str):
        return "", tu
    P = tu.prob[:, t.panel.idx]
    if heads is not None:
        P = P[..., heads]
        P = P[..., 0] if len(heads) == 1 else P
    assert np.isfinite(P).all(), f"{t.title}: a tuned model has no prediction for a scored leaf"
    picks = "; ".join(f"F{k + 1} {setting_label(c, optimizer)}" for k, c in enumerate(tu.chosen))
    return picks, MR.score_model(t.panel, P)


# --------------------------------------------------------------------------
# RESULTS_TUNED.md
# --------------------------------------------------------------------------
def tuned_markdown(tasks: list, rows: dict) -> str:
    """RESULTS_TUNED.md: a summary per task, then each task's references and tuned methods (BA, AUPRC)."""
    summary = []
    for t in tasks:
        sc = [r[4] for r in rows[t.title] if not isinstance(r[4], str)]
        v = np.array([x.ba for x in sc])
        summary.append([f"[{t.title}](#{RR.anchor(t.title)})", f"{t.chance_ba:.3f} · {t.chance_ap:.3f}",
                        RR.ref_cell(t, (MR.RULE, "all")), RR.ref_cell(t, (MR.BASELINE, "all")),
                        f"{len(sc)} of {len(rows[t.title])}",
                        f"{np.median(v):.3f} ({v.min():.3f}–{v.max():.3f})" if len(v) else ""])
    lines = ["# Results, set 2: each method tuned per fold on its own validation row", "",
             "## Score per task", "",
             *RR.table(["task", "chance", "variety-only rule", "logistic regression (204 bands)", "tuned methods ready",
                        "BA: median (range)"], summary), ""]
    for t in tasks:
        body = [["*chance*", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}"]]
        body += [[f"*{r.name}*", "" if k[0] == MR.RULE else MR.BANDS_NAME[k[1]], "", *RR.score_cells(r.score)]
                 for k, r in t.refs.items()]
        body += [[name, MR.BANDS_NAME[b], picks, *(RR.score_cells(sc) if not isinstance(sc, str) else [sc, ""])]
                 for _kind, name, b, picks, sc in rows[t.title]]
        lines += [f"## {t.title}", "",
                  *RR.table(["method (tuned per fold)", "bands", "setting chosen per fold (F = fold)",
                             "bal. acc. (mean ± SD)", "AUPRC (mean ± SD)"], body), ""]
    return "\n".join(lines)


def main() -> None:
    """Score every tuned method -> RESULTS_TUNED.md (set 2)."""
    log = get_logger("score_grid")
    meta998 = MR.load_dataset()[0]
    tasks = RR.build_tasks(meta998, get_device())
    rows = {t.title: set2_rows(t, meta998) for t in tasks}
    TUNED_OUT.write_text(tuned_markdown(tasks, rows))
    n = sum(not isinstance(r[4], str) for v in rows.values() for r in v)
    log.info("[saved] %s (%d tuned methods ready)", TUNED_OUT.relative_to(ROOT), n)


if __name__ == "__main__":
    main()
