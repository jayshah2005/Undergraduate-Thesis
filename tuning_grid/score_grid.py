"""Score the tuning grid: each test row's chosen setting (tuning_grid/RESULTS.md) and every method tuned per fold (RESULTS_TUNED.md, set 2)."""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
for p in (ROOT, HERE):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
import make_results as MR  # noqa: E402  (COMPARISONS.md's panels, scores and two-part rule, so the pages agree)
import report_runs as RR  # noqa: E402  (RESULTS.md's tasks and references, so set 1 and set 2 agree)
from grid import PLAN, SETTINGS, SGD_SETTINGS, label  # noqa: E402
from helpers.log import get_logger  # noqa: E402
from helpers.pca_common import get_device  # noqa: E402
from helpers.report_tables import delta, table  # noqa: E402

OUT = HERE / "RESULTS.md"
TUNED_OUT = ROOT / "RESULTS_TUNED.md"   # set 2: every method with a full grid, tuned per fold
FAMILY = {
    "G1": "tuned against the plan's setting, same network",
    "G2": "tuned against logistic regression",
    "G3": "tuned against the variety-only rule (pooled sets)",
}
FOLD_NAMES = [f"Fold {k + 1} (R{k + 1})" for k in MR.FOLDS]
# Added 2026-11-28 at the user's request: CNN + CBAM on red blotch, all 998 leaves, was the one disease model at
# 0.70 (0.702). It was picked by its test score, so its tuned result is an extra, read with that in mind.
EXTRA = {("all", "red_blotch"): ("small_cnn_cbam",)}


@dataclass
class Cell:
    """One setting's out-of-fold run of one model."""

    prob: np.ndarray     # (5 seeds, 998[, 4]) P(positive) or P(variety), NaN where a leaf was not tested
    fold: np.ndarray     # (998,) the test fold of each leaf, -1 if never tested
    val: np.ndarray      # (5 folds,) the mean over the 5 seeds of each seed's lowest validation loss


@dataclass
class Tuned:
    """A tuned model: the setting each test fold chose, the losses it chose on, and its predictions."""

    chosen: np.ndarray   # (5 folds,) index into grid.SETTINGS
    val: np.ndarray      # (settings, 5 folds) validation losses
    prob: np.ndarray     # (5 seeds, 998[, 4]), each fold's leaves from the setting that fold chose


# --------------------------------------------------------------------------
# Reading the grid and choosing per fold
# --------------------------------------------------------------------------
def grid_suffix(setting: tuple[float, float, float]) -> str:
    """Folder suffix of an AdamW setting as the training scripts write it ("" for the plan's setting).

    :param setting: (learning rate, weight decay, dropout).
    :type setting: tuple
    :return: e.g. "_dropout0.25_lr0.003_wd0.1".
    :rtype: str
    """
    lr, wd, do = setting
    return (("" if do == PLAN[2] else f"_dropout{do:g}") + ("" if lr == PLAN[0] else f"_lr{lr:g}")
            + ("" if wd == PLAN[1] else f"_wd{wd:g}"))


def disease_folder(source: str, network: str, setting: tuple[float, float, float]) -> Path:
    """Results folder of one single-task disease CNN at one setting (204 bands).

    :param source: The leaves it trained on: a variety, "all" or "baco_chardonnay_vidal".
    :type source: str
    :param network: A backbone of make_results.BACKBONES, e.g. "small_cnn" or "small_cnn_cbam".
    :type network: str
    :param setting: (learning rate, weight decay, dropout).
    :type setting: tuple
    :return: The folder (the plan's own folder for the plan's setting).
    :rtype: Path
    """
    root = MR.WITHIN_CNN if source in MR.WITHIN else MR.DISEASE_CNN
    return root / (MR.disease_lr.results_name(source, "all") + grid_suffix(setting)
                   + ("" if network == "small_cnn" else f"_{network}"))


def read_cell(run: Path, to998: np.ndarray, shape: tuple = ()) -> Cell | None:
    """One setting's predictions and validation losses, 5 seeds × 5 folds; None if a file is missing.

    :param run: Holds seed<s>/fold<k>.npz.
    :type run: Path
    :param to998: Position in the 998-leaf order of each leaf the run's test_idx indexes.
    :type to998: np.ndarray
    :param shape: Prediction shape per leaf: () for a disease, (4,) for variety.
    :type shape: tuple
    :return: The cell.
    :rtype: Cell | None
    """
    files = {(s, k): run / f"seed{s}" / f"fold{k}.npz" for s in MR.SEEDS for k in MR.FOLDS}
    if not all(f.exists() for f in files.values()):
        return None
    prob = np.full((len(MR.SEEDS), MR.N_LEAVES, *shape), np.nan)
    fold = np.full(MR.N_LEAVES, -1)
    val = np.zeros((len(MR.SEEDS), len(MR.FOLDS)))
    for (s, k), f in files.items():
        d = np.load(f)
        leaves = to998[d["test_idx"]]
        prob[s, leaves] = d["prob"]
        fold[leaves] = k
        v = d["val_loss"]   # per epoch; its minimum is the loss of the weights early stopping kept
        val[s, k] = np.nanmin(v) if np.isfinite(v).any() else np.inf   # a diverged run counts as the worst
    return Cell(prob=prob, fold=fold, val=val.mean(0))


def tune(cells: list[Cell]) -> Tuned:
    """Give each test fold the setting with the lowest validation loss on that fold's own validation row.

    The choice is never averaged over folds: each row is another fold's validation row, so averaging
    would let a row's test leaves help choose the setting it is scored with.

    :param cells: One per setting, in grid.SETTINGS order.
    :type cells: list[Cell]
    :return: The choices and the predictions they give.
    :rtype: Tuned
    """
    fold = cells[0].fold
    assert all(np.array_equal(c.fold, fold) for c in cells), "settings tested different leaves per fold"
    val = np.array([c.val for c in cells])
    chosen = np.where(np.isfinite(val), val, np.inf).argmin(0)
    prob = np.full_like(cells[0].prob, np.nan)
    for k in MR.FOLDS:
        prob[:, fold == k] = cells[chosen[k]].prob[:, fold == k]
    return Tuned(chosen=chosen, val=val, prob=prob)


def disease_tuned(source: str, task: str, network: str, to998: np.ndarray, partial: bool = False) -> Tuned | str:
    """Tune one disease CNN (mean pooling, 204 bands) over the grid.

    :param source: The leaves it trained on (as disease --variety).
    :type source: str
    :param task: "leafroll" or "red_blotch".
    :type task: str
    :param network: A backbone of make_results.BACKBONES.
    :type network: str
    :param to998: Positions of the source's leaves in the 998-leaf order.
    :type to998: np.ndarray
    :param partial: Choose among the settings finished so far. Only for checking this script before the
        grid ends; the page never uses it.
    :type partial: bool
    :return: The tuned model, or "pending (n of 18 settings)".
    :rtype: Tuned | str
    """
    cells = []
    for setting in SETTINGS:
        folder = disease_folder(source, network, setting)
        run = folder / "runs" / task / "mean"
        cell = read_cell(run, to998) if run.exists() else None
        if cell is not None:
            lr, wd, do = setting
            MR.check_config(folder, {"variety": source, "bands": "all", "backbone": network, "pixel_norm": "snv",
                                     "lr": lr, "weight_decay": wd, "dropout": do})
        cells.append(cell)
    done = [c for c in cells if c is not None]
    if not done or (len(done) < len(SETTINGS) and not partial):
        return f"pending ({len(done)} of {len(SETTINGS)} settings)"
    # partial: a missing setting gets an infinite loss, so it never wins
    missing = Cell(prob=np.full_like(done[0].prob, np.nan), fold=done[0].fold, val=np.full(len(MR.FOLDS), np.inf))
    return tune([c if c is not None else missing for c in cells])


# --------------------------------------------------------------------------
# Scores and comparisons
# --------------------------------------------------------------------------
def tuned_name(network: str) -> str:
    """Report name of a tuned single-task CNN, e.g. "CNN, mean pool, tuned"."""
    return f"{MR.cnn_name(network, 'mean')}, tuned"


def plan_name(network: str) -> str:
    """Report name of the plan's single-task CNN at the plan's setting, e.g. "CNN, mean pool (plan)"."""
    return f"{MR.cnn_name(network, 'mean')} (plan)"


def disease_part(meta998, device, partial: bool = False) -> tuple[list[MR.Block], dict]:
    """Every disease setting of COMPARISONS.md: the tuned CNNs beside the plan's, logistic regression and the rule.

    The panels, logistic regression, the rule and the plan's CNNs come from make_results, so the scores
    and resamples equal COMPARISONS.md's.

    :param partial: See :func:`disease_tuned`.
    :type partial: bool
    :return: One block per setting (204 bands) and {(block title, network): Tuned or why not}.
    :rtype: tuple[list[MR.Block], dict]
    """
    plan_blocks = MR.disease_blocks(meta998, device)
    cache, blocks, choices = {}, [], {}
    for s, pb in zip(MR.SETTINGS, plan_blocks):
        to998 = MR.positions(meta998, MR.disease_lr.load_meta(s.source))
        refs = [MR.BASELINE, *([MR.RULE] if s.pooled else [])]
        nets = MR.NETWORKS + EXTRA.get((s.source, s.task), ())
        models = refs + [n for nw in nets for n in (plan_name(nw), tuned_name(nw))]
        block = MR.Block(pb.title, pb.panel, models)
        block.scores.update({k: v for k, v in pb.scores.items() if k[0] in refs and k[1] == "all"})
        for nw in nets:
            block.scores[(plan_name(nw), "all")] = pb.scores[(MR.cnn_name(nw, "mean"), "all")]
            key = (s.source, s.task, nw)
            if key not in cache:   # red blotch on all 998 is scored twice (with and without Cab Franc)
                cache[key] = disease_tuned(s.source, s.task, nw, to998, partial)
            t = cache[key]
            choices[(block.title, nw)] = t
            if isinstance(t, Tuned):
                P = t.prob[:, block.panel.idx]
                assert np.isfinite(P).all(), f"{block.title}: {nw} tuned has no prediction for a scored leaf"
                block.scores[(tuned_name(nw), "all")] = MR.score_model(block.panel, P)
            else:
                block.scores[(tuned_name(nw), "all")] = t
        for nw in nets:
            MR.add_row(block, "G1", (tuned_name(nw), "all"), (plan_name(nw), "all"))
        for nw in nets:
            MR.add_row(block, "G2", (tuned_name(nw), "all"), (MR.BASELINE, "all"))
        if s.pooled:
            for nw in nets:
                MR.add_row(block, "G3", (tuned_name(nw), "all"), (MR.RULE, "all"))
        blocks.append(block)
    return blocks, choices


# --------------------------------------------------------------------------
# Set 2 (RESULTS_TUNED.md): every method with a full grid, tuned per fold
# --------------------------------------------------------------------------
def variety_folder(network: str, setting: tuple[float, float, float]) -> Path:
    """Results folder of one variety CNN (mean pooling, 204 bands) at one AdamW setting."""
    return MR.VARIETY_CNN / ("all" + grid_suffix(setting) + ("" if network == "small_cnn" else f"_{network}"))


def variety_tuned(network: str) -> Tuned | str:
    """Tune one variety CNN (mean pooling, 204 bands) over the AdamW grid, each fold on its own validation row.

    :param network: "small_cnn" or "small_resnet".
    :type network: str
    :return: The tuned model, or "pending (n of 18 settings)".
    :rtype: Tuned | str
    """
    cells = []
    for setting in SETTINGS:
        folder = variety_folder(network, setting)
        cell = read_cell(folder, np.arange(MR.N_LEAVES), (4,)) if folder.exists() else None
        if cell is not None:
            lr, wd, do = setting
            MR.check_config(folder, {"bands": "all", "backbone": network, "pooling": "mean", "pixel_norm": "snv",
                                     "lr": lr, "weight_decay": wd, "dropout": do})
        cells.append(cell)
    done = sum(c is not None for c in cells)
    if done < len(SETTINGS):
        return f"pending ({done} of {len(SETTINGS)} settings)"
    return tune(cells)


def moo_folder(network: str, optimizer: str, setting: tuple[float, float, float]) -> Path:
    """Results folder of a six-head grid setting (204 bands), named as run_moo.results_dir names it."""
    if optimizer == "adamw":
        suffix = grid_suffix(setting)
    else:   # SGD has no default rate, so the rate is always in the name; weight decay 5e-4 and dropout 0.5 are not
        lr, wd, do = setting
        suffix = ("" if do == PLAN[2] else f"_dropout{do:g}") + f"_lr{lr:g}" + ("" if wd == 5e-4 else f"_wd{wd:g}")
    return MR.MOO / f"{network}_{optimizer}{suffix}"


def moo_tuned(network: str, optimizer: str, method: str, checkpoint: str, paths: np.ndarray) -> np.ndarray | str:
    """A six-head method's tuned predictions for one checkpoint choice, from the choices moo_stage2.py recorded.

    Each test fold uses the setting with the lowest seed-0 validation loss on its own validation row
    (results/moo_<optimizer>_<network>_<method>.json); its 5 seeds supply the predictions.

    :param checkpoint: "variety", "red_blotch" or "leafroll".
    :type checkpoint: str
    :param paths: The 998 leaf paths, to check each file's leaf order.
    :type paths: np.ndarray
    :return: P per seed, leaf and head, shape (5, 998, 6), or why it is not ready.
    :rtype: np.ndarray | str
    """
    rec_path = HERE / "results" / f"moo_{optimizer}_{network}_{method}.json"
    if not rec_path.exists():
        return "pending (no choice recorded yet)"
    rec = json.loads(rec_path.read_text())
    settings = SETTINGS if optimizer == "adamw" else SGD_SETTINGS
    assert rec["settings"] == [label(s) for s in settings], f"{rec_path.name}: grid differs from grid.py"
    j = rec["checkpoints"].index(checkpoint)
    prob = np.full((len(MR.SEEDS), MR.N_LEAVES, 6), np.nan)
    missing = 0
    for k in MR.FOLDS:
        run = moo_folder(network, optimizer, settings[rec["chosen_index"][k][j]]) / method
        for s in MR.SEEDS:
            f = run / f"seed{s}" / f"fold{k}.npz"
            if not f.exists():
                missing += 1
                continue
            d = np.load(f)
            assert list(d["paths"]) == list(paths[d["test_idx"]]), f"{f}: leaf order differs"
            prob[s, d["test_idx"]] = d[f"prob_{checkpoint}"]
    if missing:
        return f"pending ({missing} of {len(MR.SEEDS) * len(MR.FOLDS)} seed × fold files missing)"
    return prob


# --------------------------------------------------------------------------
# The page
# --------------------------------------------------------------------------
def block_networks(block: MR.Block, choices: dict) -> list[str]:
    """The networks tuned in one block: the two of the grid, plus any EXTRA."""
    return [nw for nw in MR.BACKBONES if (block.title, nw) in choices]


def short(setting: tuple[float, float, float]) -> str:
    """A setting as "lr / weight decay / dropout", e.g. "0.003 / 0.1 / 0.25"."""
    return " / ".join(f"{v:g}" for v in setting)


def score_rows(block: MR.Block) -> list[str]:
    """Each model's balanced accuracy, AUC and AUPRC with 95% intervals (204 bands), then AUPRC's chance."""
    rows = [[name] + [MR.cell(block.scores.get((name, "all")), m) for m, _label in MR.SCORE_COLUMNS]
            for name in block.models]
    return table(["model"] + [label for _m, label in MR.SCORE_COLUMNS], rows) + ["", MR.ap_chance(block.panel)]


def choice_rows(block: MR.Block, choices: dict) -> list[str]:
    """The setting each test fold chose, with its validation loss and the plan setting's."""
    plan = SETTINGS.index(PLAN)
    rows = []
    for nw in block_networks(block, choices):
        t = choices[(block.title, nw)]
        if not isinstance(t, Tuned):
            rows.append([tuned_name(nw), *([t] + [""] * (len(FOLD_NAMES) - 1))])
            continue
        rows.append([tuned_name(nw), *(f"{short(SETTINGS[c])} ({t.val[c, k]:.3f} vs {t.val[plan, k]:.3f})"
                                       for k, c in enumerate(t.chosen))])
    return table(["model", *FOLD_NAMES], rows)


def block_section(block: MR.Block, choices: dict) -> list[str]:
    """One setting: scores, comparisons with the count line, then the choices."""
    lines = [f"### {block.title}", "", *score_rows(block), ""]
    if block.rows:
        families = sorted({r.family for r in block.rows}, key=list(FAMILY).index)
        lines += (["Comparisons (# column): " + "; ".join(f"**{f}** {FAMILY[f]}" for f in families) + ".", ""]
                  + MR.comparison_table(block.rows) + ["", MR.count_line(block.rows), ""])
    lines += ["Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan "
              "setting's, mean of 5 seeds):", "", *choice_rows(block, choices), ""]
    return lines


def summary_rows(blocks: list[MR.Block], choices: dict) -> list[str]:
    """One line per setting and network: plan and tuned balanced accuracy, and the marks."""
    plan = SETTINGS.index(PLAN)
    rows = []
    for bl in blocks:
        by = {(r.family, r.a): r for r in bl.rows}
        for nw in block_networks(bl, choices):
            t = choices[(bl.title, nw)]
            sc_plan, sc_tuned = bl.scores[(plan_name(nw), "all")], bl.scores[(tuned_name(nw), "all")]
            same = isinstance(t, Tuned) and bool((t.chosen == plan).all())
            cells = []
            for fam in FAMILY:
                r = by.get((fam, tuned_name(nw)))
                cells.append("" if r is None else "same model" if fam == "G1" and same
                             else f"{delta(r.ba.value, r.ba.ci)} {r.ba.mark}".strip())
            n_plan = f"{int((t.chosen == plan).sum())} of 5" if isinstance(t, Tuned) else ""
            rows.append([bl.title.split(" (")[0], MR.LABEL[nw], MR.cell(sc_plan, "ba"),
                         MR.cell(sc_tuned, "ba"), *cells, n_plan])
    return table(["setting", "network", "plan: bal. acc.", "tuned: bal. acc.", "tuned − plan",
                  "tuned − logistic regression", "tuned − variety-only rule", "folds that kept the plan's setting"],
                 rows)


def to_markdown(disease: list[MR.Block], choices: dict) -> str:
    """tuning_grid/RESULTS.md: how to read it, a summary, then every disease setting."""
    n_rows = sum(len(bl.rows) for bl in disease)
    lines = [
        "# Tuning grid: results", "",
        "Built by `tuning_grid/score_grid.py` from the saved predictions. The grid and the rule for choosing a "
        "setting are in [README.md](README.md), fixed before the runs. This is an extra analysis, not one of "
        "the plan's comparisons ([ANALYSIS_PLAN.md](../ANALYSIS_PLAN.md), \"Extra\").", "",
        "**How to read it.** Each test row (fold) uses the setting with the lowest validation loss on its own "
        "validation row: the mean over 5 seeds of each seed's lowest loss. The test rows choose nothing. A "
        "tuned model's prediction for a leaf comes from the setting that leaf's row chose. Scores, intervals "
        "and resamples are those of [COMPARISONS.md](../COMPARISONS.md), and \"plan\" is the plan's model (lr 1e-3, "
        "weight decay 1e-2, dropout 0.5), the same row as there. A comparison gets ✓ (A better) or ✗ (A worse) "
        "only when its paired 95% interval excludes 0 and A beats (or loses to) B in at least 4 of the 5 seeds.",
        "",
        "## Summary", "",
        f"Disease, 204 bands, mean pooling; Δ balanced accuracy [95% CI] and the mark ({n_rows} comparisons):", "",
        *summary_rows(disease, choices), "",
        "CNN + CBAM is tuned on red blotch, all 998 leaves, only. It was added after the grid because it was "
        "the one disease model at 0.70, so it was chosen by its test score and its tuned result is likely "
        "optimistic.", "",
        "MOO and variety: scored here when their grids finish.", "",
        "## Disease", "",
    ]
    for bl in disease:
        lines += block_section(bl, choices)
    return "\n".join(lines)


# --------------------------------------------------------------------------
# RESULTS_TUNED.md (set 2)
# --------------------------------------------------------------------------
TUNED_READ = (
    "**How to read it.** A method is a network, its pooling and its optimizer, fixed on every fold. What adapts is "
    "the training setting (AdamW: learning rate, weight decay, dropout; SGD: learning rate, weight decay, dropout): "
    "each test row uses the setting with the lowest validation loss on its own validation row, so the test rows "
    "choose nothing ([tuning_grid/README.md](tuning_grid/README.md), rule fixed before the runs). Single-task CNNs "
    "choose on the mean over 5 seeds of each seed's lowest validation loss; six-head models on seed 0's, after "
    "which the chosen setting's other 4 seeds were trained. Logistic regression picks C on each fold's validation "
    "row, as in set 1. Only methods with the full grid are here: the single-task CNN and small ResNet with mean "
    "pooling, and the 8 six-head methods on both networks with AdamW and with SGD (attention pooling), all on 204 "
    "bands. ECA, CBAM, single-task attention pooling and RGB were trained at the plan's setting only, so they are "
    "on set 1 ([RESULTS.md](RESULTS.md)) alone. CNN + CBAM on pooled red blotch was also tuned, but it was added "
    "after its test score was seen, so it is left out here (it is on "
    "[tuning_grid/RESULTS.md](tuning_grid/RESULTS.md), labelled). The setting each fold chose: "
    "[tuning_grid/RESULTS.md](tuning_grid/RESULTS.md) (single-task) and `tuning_grid/results/moo_*.json` "
    "(six-head). Scores, intervals and references as on [RESULTS.md](RESULTS.md): the 5 test rows pooled into "
    "one confusion matrix, seeds averaged first; BA at P ≥ 0.5 (chance 0.5; variety 0.25); AUPRC chance is the "
    "share of diseased leaves; brackets are 95% intervals from 2000 resamples of leaves within row × class.")


def tuned_scores(meta998, device) -> tuple[list, dict]:
    """Every task of RESULTS.md with its references, and each method with a full grid, tuned per fold.

    :return: The tasks (report_runs.Task, with panels and references) and
        {task title: [(method, make_results.Score or why it is not ready)]}.
    :rtype: tuple[list, dict]
    """
    tasks = RR.build_tasks(meta998, device)
    by_setting = {t.setting: t for t in tasks if t.setting is not None}
    paths = meta998.path.to_numpy()
    out: dict = {t.title: [] for t in tasks}

    def add(t, name: str, P) -> None:
        """Score one tuned method on one task's leaves, or note why it is not ready."""
        if isinstance(P, str):
            out[t.title].append((name, P))
            return
        P = P[:, t.panel.idx]
        assert np.isfinite(P).all(), f"{t.title}: {name} has no prediction for a scored leaf"
        out[t.title].append((name, MR.score_model(t.panel, P)))

    # 1. single-task CNNs: variety, then every disease setting
    for nw in MR.NETWORKS:
        tu = variety_tuned(nw)
        add(tasks[0], MR.cnn_name(nw, "mean"), tu.prob if isinstance(tu, Tuned) else tu)
    cache: dict = {}
    for s in MR.SETTINGS:
        to998 = MR.positions(meta998, MR.disease_lr.load_meta(s.source))
        for nw in MR.NETWORKS:
            key = (s.source, s.task, nw)
            if key not in cache:   # red blotch on all 998 is scored twice (with and without Cab Franc)
                cache[key] = disease_tuned(s.source, s.task, nw, to998)
            tu = cache[key]
            add(by_setting[s], MR.cnn_name(nw, "mean"), tu.prob if isinstance(tu, Tuned) else tu)
    # 2. six-head methods: each head on the tasks it is scored on in RESULTS.md
    heads_on = [(ck, tasks[0] if st is None else by_setting[st]) for ck, _title, st in MR.MOO_TASKS]
    heads_on.append(("leafroll", by_setting[RR.LEAFROLL_ALL]))
    for opt in MR.OPTIMIZERS:
        for nw in MR.NETWORKS:
            for method in MR.METHODS:
                for ck, t in heads_on:
                    P = moo_tuned(nw, opt, method, ck, paths)
                    if not isinstance(P, str):
                        heads = MR.MOO_CHECKPOINTS[ck]
                        P = P[:, :, heads]
                        P = P[:, :, 0] if len(heads) == 1 else P
                    add(t, MR.moo_name(nw, opt, method), P)
    return tasks, out


def tuned_markdown(tasks: list, out: dict) -> str:
    """RESULTS_TUNED.md: a summary per task, then each task's references and tuned methods."""
    rows = []
    for t in tasks:
        sc = [s for _n, s in out[t.title] if not isinstance(s, str)]
        v = np.array([s.ba for s in sc])
        rows.append([f"[{t.title}](#{RR.anchor(t.title)})", f"{t.chance_ba:.3f} · {t.chance_ap:.3f}",
                     RR.ref_cell(t, (MR.RULE, "all")), RR.ref_cell(t, (MR.BASELINE, "all")),
                     f"{len(sc)} of {len(out[t.title])}",
                     f"{np.median(v):.3f} ({v.min():.3f}–{v.max():.3f})" if len(v) else ""])
    lines = ["# Results, set 2: each method tuned per fold on its own validation row", "",
             "Built by `tuning_grid/score_grid.py` from the saved predictions. Set 1, every method at one fixed "
             "setting, is [RESULTS.md](RESULTS.md).", "", TUNED_READ, "",
             "## Score per task", "",
             "BA · AUPRC for the references; for the tuned methods, how many are finished and their median balanced "
             "accuracy with its range (the highest of many methods is optimistic, since it is picked after seeing the "
             "test rows).", "",
             *table(["task", "chance", "variety-only rule", "logistic regression (204 bands)", "tuned methods ready",
                     "BA: median (range)"], rows), ""]
    for t in tasks:
        body = [["*chance*", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}", "0.500"]]
        body += [[f"*{r.name}*" + ("" if k[0] == MR.RULE else f" *({MR.BANDS_NAME[k[1]]})*"), *RR.score_cells(r.score)]
                 for k, r in t.refs.items()]
        body += [[name, *(RR.score_cells(s) if not isinstance(s, str) else [s, "", ""])] for name, s in out[t.title]]
        lines += [f"## {t.title}", "",
                  *table(["method (tuned per fold)", "bal. acc. [95% CI]", "AUPRC [95% CI]", "AUC [95% CI]"], body),
                  ""]
    return "\n".join(lines)


def main() -> None:
    """Score the finished grids -> tuning_grid/RESULTS.md (single-task details) and RESULTS_TUNED.md (set 2)."""
    log = get_logger("score_grid")
    meta998 = MR.load_dataset()[0]
    device = get_device()
    disease, choices = disease_part(meta998, device)
    OUT.write_text(to_markdown(disease, choices))
    tasks, tuned = tuned_scores(meta998, device)
    TUNED_OUT.write_text(tuned_markdown(tasks, tuned))
    log.info("[saved] %s (%d comparisons) and %s", OUT.relative_to(ROOT), sum(len(bl.rows) for bl in disease),
             TUNED_OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
