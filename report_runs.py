"""Build RESULTS.md (set 1: each method at the one setting with the lowest validation loss), ALL_RUNS.md and every run folder's report."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch

import make_results as MR   # panels, resamples and scores, shared with set 2 (tuning_grid/score_grid.py)
from helpers.log import get_logger
from helpers.pca_common import VARIETIES, get_device
from helpers.report_tables import FOLDS as FOLD_NAMES, table as _table
from scoring import binary_metrics   # the disease folder's yes/no metrics (imported through make_results' path)

ROOT = MR.ROOT
OUT, ALL_OUT = ROOT / "RESULTS.md", ROOT / "ALL_RUNS.md"
# Each category folder gets its own RESULTS.md and CONFIGURATIONS.md (asked for 2026-12-07), its models only.
FAMILIES = {"variety": ROOT / "variety_classification", "disease": ROOT / "disease_classification",
            "moo": ROOT / "moo_single_task_learning"}
PLAN_ADAMW = (0.001, 0.01, 0.5)                  # lr, weight decay, dropout of the plan's runs
GRID_NAME = re.compile(r"_(lr|wd|dropout)\d")    # a tuning-grid folder has one of these in its name
VARIETY_TASK = "Variety (4 classes), all 998 leaves"
# Pooled = all 998 leaves, trained and scored, for every model (since 2026-12-08). Pooled leafroll (source
# "all998") keeps Cab Franc (1 leafroll leaf in 250): single-task runs from run_pooled_998.py, six-head runs from
# the *_all998 folders; logistic regression and the rule are refitted on all 998 leaves. Cab Franc is almost all
# negative, so telling the variety apart raises every pooled leafroll score: read it against the rule.
ALL_SETTINGS = MR.SETTINGS


def table(header: list[str], rows: list[list[str]]) -> list[str]:
    """helpers.report_tables.table, refusing a row whose cell count differs from the header's."""
    bad = [r for r in rows if len(r) != len(header)]
    assert not bad, f"{len(bad)} rows do not match the header {header}: {bad[0]}"
    return _table(header, rows)


# --------------------------------------------------------------------------
# Tasks: the scored sets of leaves
# --------------------------------------------------------------------------
@dataclass
class Task:
    """One scored task: the variety task or one of make_results.SETTINGS."""

    title: str
    panel: MR.Panel
    setting: MR.Setting | None          # None for variety
    chance_ba: float
    chance_ap: float
    refs: dict = field(default_factory=dict)        # {(name, bands): Scored} logistic regression, the rule
    entries: list = field(default_factory=list)     # [Scored] every finished CNN, all folders

    @property
    def binary(self) -> bool:
        return self.setting is not None


@dataclass
class Model:
    """One trained model: a folder holding seed<s>/fold<k>.npz."""

    kind: str          # "variety", "disease" or "moo"
    folder: Path       # the run folder, where the report goes
    path: Path         # the model's own folder
    name: str          # e.g. "small ResNet + CBAM, mean pool"
    bands: str         # "all" or "rgb"
    setting: str       # training setting in words
    plan: bool         # the plan's setting (not a tuning-grid one)
    source: str = "all"       # disease: the leaves it trained on
    task: str | None = None   # disease: "leafroll" or "red_blotch"
    seeds: dict = field(default_factory=dict)   # {fold: [seeds with a file]}

    @property
    def label(self) -> str:
        """Name, bands and setting in one line, for the rankings."""
        return f"{self.name} · {MR.BANDS_NAME[self.bands]} · {self.setting}"

    @property
    def report(self) -> str:
        """Link target of the run folder's report, relative to the repo root."""
        return f"{self.folder.relative_to(ROOT)}/final_report.md"


@dataclass
class Scored:
    """One model (or reference) on one task: its scores and the predictions they came from."""

    model: Model | None
    name: str
    score: MR.Score
    P: np.ndarray                    # per seed on the panel's leaves, (S, n) or (S, n, K); S = 1 for a single fit
    val: np.ndarray | None = None    # (5 folds,) mean over seeds of each seed's lowest validation loss; None if not comparable
    own_val: np.ndarray | None = None   # the same loss even when not comparable across kinds (six-head variety heads)


def seeds_text(seeds: dict) -> str:
    """Which seeds finished on which folds, e.g. "5 seeds × 5 folds" or "seed 0 on all 5 folds; seeds 0–4 on folds 2, 4"."""
    if all(sorted(v) == list(MR.SEEDS) for v in seeds.values()) and len(seeds) == 5:
        return "5 seeds × 5 folds"
    groups: dict = {}
    for k in sorted(seeds):
        groups.setdefault(tuple(sorted(seeds[k])), []).append(k + 1)
    parts = []
    for s, folds in sorted(groups.items(), key=lambda g: len(g[0])):
        who = f"seed {s[0]}" if len(s) == 1 else ("seeds 0–4" if s == tuple(MR.SEEDS) else
                                                  "seeds " + ", ".join(map(str, s)))
        where = "all 5 folds" if len(folds) == 5 else ("fold " if len(folds) == 1 else "folds ") + ", ".join(map(str, folds))
        parts.append(f"{who} on {where}")
    return "; ".join(parts)


def pooled998_baseline(meta998, y: np.ndarray, device: torch.device, bands: str) -> np.ndarray:
    """Logistic regression (the shared recipe) fitted and scored on all 998 leaves, out of fold, (998,)."""
    fold = MR.disease_lr.fold_of(meta998)
    feats = MR.disease_lr.load_features("all", device, bands)
    p = np.full(len(y), np.nan)
    for k in MR.FOLDS:
        tr, va, te = MR.disease_lr.fold_split(fold, k)
        p[te] = MR.disease_lr.baseline_fold(feats, y, tr, va, te)
    return p


def pooled998_rule(meta998, y: np.ndarray) -> np.ndarray:
    """The variety-only rule (make_results.variety_rule) with every variety in, Cab Franc too, out of fold, (998,)."""
    fold, variety = MR.disease_lr.fold_of(meta998), meta998.variety.to_numpy()
    p = np.full(len(y), np.nan)
    for k in MR.FOLDS:
        tr, _va, te = MR.disease_lr.fold_split(fold, k)
        w = (1 - y[tr]).sum() / y[tr].sum()
        for v in np.unique(variety[te]):
            r = y[tr][variety[tr] == v].mean()
            p[te[variety[te] == v]] = r * w / (r * w + 1 - r)
    return p


def build_tasks(meta998, device: torch.device) -> list[Task]:
    """The variety task and every disease setting, with the same panels (so the same resamples) as make_results.

    Logistic regression (204 bands and RGB) and, on pooled sets, the variety-only rule are scored as references.
    """
    y_var = meta998.variety.map(VARIETIES.index).to_numpy()
    fold998 = MR.disease_lr.fold_of(meta998)
    vp = MR.panel_of(np.arange(MR.N_LEAVES), y_var, fold998, len(VARIETIES), device)
    var = Task(VARIETY_TASK, vp, None, 1 / len(VARIETIES), 1 / len(VARIETIES))
    for b in MR.BANDS:
        P = MR.variety_lr(meta998, b)
        var.refs[(MR.BASELINE, b)] = Scored(None, MR.BASELINE, MR.score_model(vp, P), P)
    tasks = [var]
    group = MR.disease_lr.row_groups(meta998)
    panels, base, rules = {}, {}, {}
    for s in ALL_SETTINGS:
        y = MR.disease_lr.task_labels(meta998, s.task)
        idx = np.flatnonzero(meta998.variety.isin(s.scored).to_numpy())
        if (s.task, s.scored) not in panels:
            panels[(s.task, s.scored)] = MR.panel_of(idx, y, group, 2, device)
        panel = panels[(s.task, s.scored)]
        t = Task(f"{MR.TASK_NAME[s.task]}, {s.title}", panel, s, 0.5, float(panel.y.double().mean()))
        if s.source == "all998":   # the standard recipes leave Cab Franc out of leafroll: refit on all 998
            for b in MR.BANDS:
                P = pooled998_baseline(meta998, y, device, b)
                t.refs[(MR.BASELINE, b)] = Scored(None, MR.BASELINE, MR.score_model(panel, P[None]), P[None])
            P = pooled998_rule(meta998, y)
            t.refs[(MR.RULE, "all")] = Scored(None, MR.RULE, MR.score_model(panel, P[None]), P[None])
            tasks.append(t)
            continue
        meta = MR.leaf_table(s.source)
        to998 = MR.positions(meta998, meta)
        for b in MR.BANDS:
            if (s.source, s.task, b) not in base:
                p = np.full(MR.N_LEAVES, np.nan)
                p[to998] = MR.disease_lr.run_baselines(meta, MR.disease_lr.load_features(s.source, device, b),
                                                       [s.task])[s.task]
                base[(s.source, s.task, b)] = p
            P = base[(s.source, s.task, b)][panel.idx]
            t.refs[(MR.BASELINE, b)] = Scored(None, MR.BASELINE, MR.score_model(panel, P[None]), P[None])
        if s.pooled:
            if (s.source, s.task) not in rules:
                p = np.full(MR.N_LEAVES, np.nan)
                p[to998] = MR.variety_rule(meta, s.task)
                rules[(s.source, s.task)] = p
            P = rules[(s.source, s.task)][panel.idx]
            t.refs[(MR.RULE, "all")] = Scored(None, MR.RULE, MR.score_model(panel, P[None]), P[None])
        tasks.append(t)
    return tasks


# --------------------------------------------------------------------------
# Finding every trained model
# --------------------------------------------------------------------------
def flat_config(folder: Path) -> dict:
    """A run folder's config.json with its nested training settings lifted to the top."""
    cfg = json.loads((folder / "config.json").read_text())
    return {**cfg, **cfg.get("training", {}), **cfg.get("train_config", {})}


def adamw_setting(c: dict) -> tuple[str, bool]:
    """An AdamW setting in words, and whether it is the plan's."""
    s = (c["lr"], c["weight_decay"], c["dropout"])
    return f"AdamW lr {s[0]:g}, weight decay {s[1]:g}, dropout {s[2]:g}", s == PLAN_ADAMW


def complete(m) -> bool:
    """Every seed on every fold (5 x 5 fold files): only then is a model scored and on the pages (since 2026-12-08,
    when 5 seeds became the rule everywhere); before that it is in progress."""
    return len(m.seeds) == 5 and all(sorted(v) == list(MR.SEEDS) for v in m.seeds.values())


def seed_map(path: Path) -> dict:
    """{fold: [seeds with a file]} for one model folder."""
    out: dict = {}
    for f in path.glob("seed*/fold*.npz"):
        out.setdefault(int(f.stem[4:]), []).append(int(f.parent.name[4:]))
    return out


def find_models() -> list[Model]:
    """Every model folder of the three CNN categories (smoke runs left out)."""
    models = []
    for folder in sorted(p for p in MR.VARIETY_CNN.iterdir() if (p / "config.json").exists()):
        c = flat_config(folder)
        text, _plan = adamw_setting(c)
        models.append(Model("variety", folder, folder, MR.cnn_name(c["backbone"], c["pooling"]), c["bands"], text,
                            not GRID_NAME.search(folder.name)))
    for root in (MR.DISEASE_CNN, MR.WITHIN_CNN):
        for folder in sorted(p for p in root.iterdir() if (p / "config.json").exists()):
            c = flat_config(folder)
            text, _plan = adamw_setting(c)
            for run in sorted((folder / "runs").glob("*/*")):
                if run.parent.name in MR.TASK_NAME:
                    source = "all998" if folder.name.startswith("all998") else c["variety"]
                    models.append(Model("disease", folder, run, MR.cnn_name(c["backbone"], run.name), c["bands"], text,
                                        not GRID_NAME.search(folder.name), source=source, task=run.parent.name))
    for folder in sorted(p for p in MR.MOO.iterdir() if (p / "config.json").exists()):
        c = flat_config(folder)
        cfg = json.loads((folder / "config.json").read_text())
        opt, net = c["optimizer"], c["backbone"]
        bands = "rgb" if folder.name.startswith(f"{net}_{opt}_rgb") else "all"
        wd = c["weight_decay"] if opt == "adamw" else c["sgd_weight_decay"]
        if not folder.name.endswith("_all998") or (wd, c["dropout"]) != _grid().MOO_FIXED[opt]:
            continue   # six-head pages: all 998 leaves (unmasked), fixed weight decay and dropout (2026-12-08)
        for method in MR.METHODS:
            if not (folder / method).is_dir():
                continue
            if opt == "adamw":
                text, _plan = adamw_setting(c)
            else:
                lr = cfg.get("by_method", {}).get(method, {}).get("sgd_lr")
                text = (f"SGD lr {lr:g}" if lr else "SGD lr ?") + (f", weight decay {c['sgd_weight_decay']:g}, "
                                                                    f"dropout {c['dropout']:g}, momentum 0.9")
            models.append(Model("moo", folder, folder / method, MR.moo_name(net, opt, method), bands, text,
                                not GRID_NAME.search(folder.name)))
    for m in models:
        m.seeds = seed_map(m.path)
    return models


# --------------------------------------------------------------------------
# Reading and scoring
# --------------------------------------------------------------------------
def read_model(m: Model, to998: np.ndarray, paths: np.ndarray) -> dict:
    """A model's predictions over the 998 leaves, one row per seed.

    :return: {key: (5 seeds, 998, *shape), NaN where untested}, {key: (5,) validation loss per fold: the mean over
        that fold's finished seeds of each seed's lowest loss (all 5 seeds once the sweep is done; set 2 uses the same)}.
    """
    keys = {"variety": [("prob", "val_loss")], "disease": [("prob", "val_loss")],
            "moo": [(f"prob_{c}", f"val_loss_{c}") for c in MR.MOO_CHECKPOINTS]}[m.kind]
    shape = {"variety": (4,), "disease": (), "moo": (6,)}[m.kind]
    stack = {k: np.full((len(MR.SEEDS), MR.N_LEAVES, *shape), np.nan) for k, _ in keys}
    per_seed = {k: [[] for _ in range(5)] for k, _ in keys}
    for k, seeds in m.seeds.items():
        for s in seeds:
            try:
                d = dict(np.load(m.path / f"seed{s}" / f"fold{k}.npz"))
            except (OSError, ValueError, EOFError):   # the queue is still writing it: left for the next build
                continue
            leaves = to998[d["test_idx"]]
            if "paths" in d:
                assert list(d["paths"]) == list(paths[leaves]), f"{m.path}: leaf order differs"
            for pk, vk in keys:
                stack[pk][s, leaves] = d[pk]
                v = np.asarray(d[vk], dtype=float)
                per_seed[pk][k].append(np.nanmin(v) if np.isfinite(v).any() else np.inf)   # diverged: the worst
    val = {pk: np.array([np.mean(x) if x else np.nan for x in folds]) for pk, folds in per_seed.items()}
    return stack, val


def model_tasks(m: Model, tasks: list[Task]) -> list[tuple[Task, str, list[int] | None, bool]]:
    """The tasks a model is scored on: (task, prediction key, heads or None, its validation loss is comparable).

    Selection compares validation losses of the same kind on the same validation leaves: the variety CNNs'
    cross-entropy among themselves; for a disease, the class-weighted cross-entropy of the single-task CNNs and
    of the six-head model's disease head (same leaves, same weighting). The six-head variety heads use a
    different loss, so they are ranked but never selected.
    """
    by_setting = {t.setting: t for t in tasks if t.setting is not None}
    if m.kind == "variety":
        return [(tasks[0], "prob", None, True)]
    if m.kind == "disease":
        out = [(t, "prob", None, True) for s, t in by_setting.items() if s.source == m.source and s.task == m.task]
        return out
    # Six heads: one checkpoint for every task, the epoch with the lowest summed validation loss of all six heads
    # (the user's choice, 2026-12-08: one network for all tasks). The per-task checkpoints stay in the fold files.
    # That summed loss compares only among six-head models, so it never ranks them against single-task CNNs.
    out = []
    for task, _title, setting in MR.MOO_TASKS:
        t = tasks[0] if setting is None else by_setting[setting]
        out.append((t, "prob_all", MR.MOO_CHECKPOINTS[task], False))
    return out


def score_all(models: list[Model], tasks: list[Task], meta998) -> dict:
    """Score every finished model on each of its tasks; {model path: [(Task, Scored) or (Task, why not)]}."""
    paths = meta998.path.to_numpy()
    to998 = {}
    out = {}
    for m in models:
        out[m.path] = []
        if not m.seeds:
            continue
        if m.kind == "disease":
            if m.source not in to998:
                to998[m.source] = MR.positions(meta998, MR.leaf_table(m.source))
            idx = to998[m.source]
        else:
            idx = np.arange(MR.N_LEAVES)
        done = complete(m)
        pred, val = read_model(m, idx, paths) if done else (None, None)
        for t, key, heads, comparable in model_tasks(m, tasks):
            if not done:
                out[m.path].append((t, f"in progress ({sum(map(len, m.seeds.values()))} fold files, "
                                       f"{len(m.seeds)} of 5 folds)"))
                continue
            P = pred[key][:, t.panel.idx]   # (5 seeds, n[, K]): every seed is scored alone
            if heads is not None:
                P = P[..., heads]
                P = P[..., 0] if len(heads) == 1 else P
            if not np.isfinite(P).all():
                out[m.path].append((t, "diverged (no prediction for some leaves)"))
                continue
            sc = Scored(m, m.name, MR.score_model(t.panel, P), P, val[key] if comparable else None,
                        val[key])
            t.entries.append(sc)
            out[m.path].append((t, sc))
    return out


def sub_metric(t: Task, P: np.ndarray, mask: np.ndarray) -> tuple[float, float]:
    """Balanced accuracy and AUPRC on a subset of a task's leaves, each seed scored alone, mean over seeds.

    :param P: (S, n[, K]) per seed on the task's leaves.
    """
    sub = MR.Panel(idx=t.panel.idx[mask], y=t.panel.y[torch.tensor(mask, device=t.panel.y.device)],
                   n_classes=t.panel.n_classes, w=None)
    Pm = torch.tensor(P[:, mask], dtype=torch.float64, device=t.panel.y.device)
    v = torch.stack([torch.stack(MR.metric_triple(sub, p)) for p in Pm]).mean(0)
    return v[0].item(), v[2].item()


# --------------------------------------------------------------------------
# Per-folder reports
# --------------------------------------------------------------------------
def counts(t: Task) -> str:
    """"(637 + / 361 −)" for a disease task, "(998 leaves)" for variety."""
    if not t.binary:
        return f"({len(t.panel.idx)} leaves)"
    pos = int(t.panel.y.sum())
    return f"({pos} + / {len(t.panel.idx) - pos} −)"


def msd(mean: float, sd: float) -> str:
    """'0.921 ± 0.008' (mean ± SD over seeds); the mean alone for a single fit (SD NaN); — when undefined."""
    if mean != mean:
        return "—"
    return f"{mean:.3f}" if sd != sd else f"{mean:.3f} ± {sd:.3f}"


def seeds_msd(values) -> str:
    """Mean ± sample SD of per-seed values, ignoring undefined ones (e.g. precision with no positive call)."""
    v = np.asarray(values, dtype=float)
    v = v[np.isfinite(v)]
    if not len(v):
        return "—"
    return msd(v.mean(), v.std(ddof=1) if len(v) > 1 else float("nan"))


def score_cells(sc: MR.Score) -> list[str]:
    """Balanced accuracy and AUPRC, mean ± SD over seeds (the only metrics shown, since 2026-12-08)."""
    return [msd(sc.ba, sc.ba_sd), msd(sc.ap, sc.ap_sd)]


def fold_cells(t: Task, s: Scored, fold: np.ndarray) -> list[str]:
    """Each fold's balanced accuracy · AUPRC."""
    out = []
    for k in MR.FOLDS:
        ba, ap = sub_metric(t, s.P, fold == k)
        out.append(f"{ba:.3f} · {ap:.3f}")
    return out


def task_section(t: Task, rows: list, bands: str, fold: np.ndarray, varieties: np.ndarray) -> list[str]:
    """One task in a run folder's final_report.md: references, then this folder's models, then per variety."""
    head = ["model", "bal. acc. (mean ± SD)", "AUPRC (mean ± SD)",
            *[f"{f}: BA · AUPRC" for f in FOLD_NAMES]]
    body = [["*chance*", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}", *[""] * 5]]
    refs = [t.refs[k] for k in ((MR.RULE, "all"), (MR.BASELINE, bands)) if k in t.refs]
    for r in refs:
        body.append([f"*{r.name}" + (f" ({MR.BANDS_NAME[bands]})*" if r.name == MR.BASELINE else "*"),
                     *score_cells(r.score), *fold_cells(t, r, fold)])
    for name, s in rows:
        if isinstance(s, Scored):
            body.append([f"**{name}**", *score_cells(s.score), *fold_cells(t, s, fold)])
        else:
            body.append([f"**{name}**", s, *[""] * 6])
    lines = [f"## {t.title} {counts(t)}", "", *table(head, body)]
    scored = [(n, s) for n, s in rows if isinstance(s, Scored)]
    vs = sorted(set(varieties))
    if t.binary and len(vs) > 1 and scored:
        prow = [[f"*{r.name}*", *(" · ".join(f"{x:.3f}" for x in sub_metric(t, r.P, varieties == v)) for v in vs)]
                for r in refs]
        prow += [[f"**{n}**", *(" · ".join(f"{x:.3f}" for x in sub_metric(t, s.P, varieties == v)) for v in vs)]
                 for n, s in scored]
        lines += ["", "**Per variety** (BA · AUPRC)", "", *table(["model", *vs], prow)]
    return lines + [""]


def binary_metric_rows(t: Task, rows: list) -> list[str]:
    """Every yes/no metric as mean ± SD over seeds (each seed scored alone), then the mean confusion counts."""
    y = t.panel.y.double()
    mets, cnt = [], []
    for name, s in rows:
        if not isinstance(s, Scored):
            continue
        per = [binary_metrics(torch.tensor(p, dtype=torch.float64, device=y.device), y) for p in s.P]
        get = lambda k: [m[k].item() for m in per]   # noqa: E731
        mets.append([name, *(seeds_msd(get(k)) for k in ("accuracy", "sensitivity", "specificity", "precision", "f1"))])
        cnt.append([name, *(f"{np.mean(get(k)):.1f}" for k in ("tp", "fn", "fp", "tn"))])
    return (table(["model", "accuracy (mean ± SD)", "sensitivity (mean ± SD)", "specificity (mean ± SD)",
                   "precision (mean ± SD)", "F1 (mean ± SD)"], mets)
            + ["", "**Confusion counts** (P ≥ 0.5, mean over seeds)", "",
               *table(["model", "true +, called +", "true +, called −", "true −, called +", "true −, called −"], cnt)])


def variety_metric_rows(t: Task, rows: list) -> list[str]:
    """Accuracy, per-variety recall and precision (mean ± SD over seeds) and the mean confusion matrix."""
    y = t.panel.y
    K = len(VARIETIES)
    acc, per, conf = [], [], []
    for name, s in rows:
        if not isinstance(s, Scored):
            continue
        pred = torch.tensor(s.P, device=y.device).argmax(-1)                  # (S, n)
        acc.append([name, seeds_msd((pred == y).double().mean(1).tolist())])
        cm = torch.stack([torch.bincount(y * K + p, minlength=K * K).reshape(K, K) for p in pred]).double()  # (S, K, K)
        for k, v in enumerate(VARIETIES):
            rec = (cm[:, k, k] / cm[:, k, :].sum(1).clamp(min=1)).tolist()
            prec = (cm[:, k, k] / cm[:, :, k].sum(1).clamp(min=1)).tolist()
            per.append([name, v, seeds_msd(rec), seeds_msd(prec)])
            conf.append([name, v, *(f"{x:.1f}" for x in cm[:, k, :].mean(0).tolist())])
    return (table(["model", "accuracy (mean ± SD)"], acc)
            + ["", *table(["model", "variety", "recall (mean ± SD)", "precision (mean ± SD)"], per)]
            + ["", "**Confusion counts** (mean over seeds)", "",
               *table(["model", "true \\ predicted", *VARIETIES], conf)])


def folder_title(ms: list[Model]) -> str:
    """Title of a run folder's report."""
    m = ms[0]
    what = {"variety": "Variety CNN", "disease": "Disease CNN", "moo": "Six-head CNN (MOO)"}[m.kind]
    if m.kind == "disease":
        src = {"all": "all 998 leaves", "all998": "all 998 leaves", "baco_chardonnay_vidal": "Baco + Chardonnay + Vidal"
               }.get(m.source, m.source)
        return f"{what}: {MR.LABEL[flat_config(m.folder)['backbone']]}, {src}, {MR.BANDS_NAME[m.bands]}"
    if m.kind == "moo":
        net, opt = m.name.split(", ")[:2]   # "six-head CNN", "AdamW"
        return f"{what}: {net.replace('six-head ', '')}, {opt}, {MR.BANDS_NAME[m.bands]}"
    return f"{what}: {m.name}, {MR.BANDS_NAME[m.bands]}"


def folder_reports(models: list[Model], scored: dict, meta998) -> int:
    """Write final_report.md and metrics.md in every run folder; returns how many folders."""
    fold998 = MR.disease_lr.fold_of(meta998)
    var998 = meta998.variety.to_numpy()
    by_folder: dict = {}
    for m in models:
        by_folder.setdefault(m.folder, []).append(m)
    n = 0
    for folder, ms in by_folder.items():
        if not any(m.seeds for m in ms):
            continue
        m0 = ms[0]
        up = "../" * len(folder.relative_to(ROOT).parts)
        same = len({m.setting for m in ms}) == 1   # a plan SGD folder: each method has its own rate
        if m0.plan:
            plan = ("the plan's SGD setting; each method's rate was chosen on the validation rows"
                    if "SGD" in m0.setting else "the plan's setting")
        else:
            plan = ("a tuning-grid setting ([tuning_grid/README.md]"
                    f"({up}tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, "
                    "dropout 0.5")
        what = [f"{MR.TASK_NAME[m.task] + ', ' if m.task else ''}{m.name}"
                + ("" if same else f" ({m.setting})") + ": "
                + (seeds_text(m.seeds) if complete(m)
                   else f"in progress ({sum(map(len, m.seeds.values()))} of 25 fold files so far)")
                for m in ms if m.seeds and (not complete(m) or scored.get(m.path))]
        lines = [f"# {folder_title(ms)}", "",
                 f"**Training.** {m0.setting if same else 'see each model below'} ({plan}). "
                 f"Folder `{folder.relative_to(ROOT)}`.", "",
                 "**What finished.**", "", *(f"- {w}" for w in what), ""]
        mlines = [f"# {folder_title(ms)}: every metric", ""]
        tasks_here: dict = {}
        for m in ms:
            for t, s in scored.get(m.path, []):
                tasks_here.setdefault(t.title, (t, []))[1].append((m.name, s))
        if not tasks_here:   # no model here is on a page any more (748-leaf leafroll, masked six-head): keep its old report
            continue
        for title, (t, rows) in tasks_here.items():
            fold, varieties = fold998[t.panel.idx], var998[t.panel.idx]
            lines += task_section(t, rows, m0.bands, fold, varieties)
            mlines += [f"## {title} {counts(t)}", "",
                       *(binary_metric_rows(t, rows) if t.binary else variety_metric_rows(t, rows)), ""]
        (folder / "final_report.md").write_text("\n".join(lines))
        (folder / "metrics.md").write_text("\n".join(mlines))
        n += 1
    return n


# --------------------------------------------------------------------------
# RESULTS.md and ALL_RUNS.md
# --------------------------------------------------------------------------
def link(s: Scored, up: str = "") -> str:
    """A model's label linked to its folder's report."""
    return f"[{s.model.label}]({up}{s.model.report})"


def ref_cell(t: Task, key: tuple) -> str:
    """A reference's BA · AUPRC, or blank."""
    r = t.refs.get(key)
    return "" if r is None else f"{r.score.ba:.3f} · {r.score.ap:.3f}"


def mean_own(e: Scored) -> float:
    """mean_val on own_val: comparable only among models of the same kind (e.g. six-head variety heads)."""
    v = np.where(np.isfinite(e.own_val), e.own_val, np.inf)
    return float(v.mean())


def mean_val(e: Scored) -> float:
    """Mean over the 5 folds of the per-fold validation loss (mean over seeds); inf when a fold diverged or has none.

    Every model of a task shares the same validation rows, so the means compare. A missing fold counts as
    worst rather than being skipped, so no model is ranked on four folds against others' five.
    """
    v = np.where(np.isfinite(e.val), e.val, np.inf)
    return float(v.mean())


def by_validation(t: Task) -> tuple[list[Scored], list[Scored]]:
    """A task's models with a comparable validation loss, lowest mean first; then the others (by test BA)."""
    ranked = sorted((e for e in t.entries if e.val is not None), key=lambda e: (mean_val(e), -e.score.ba))
    other = sorted((e for e in t.entries if e.val is None), key=lambda e: (-e.score.ba, -e.score.ap))
    return ranked, other


def val_cell(e: Scored) -> str:
    """Mean validation loss, or why there is none."""
    if e.val is None:   # the six-head variety heads: comparable among six-head models only
        return "not comparable" if e.own_val is None else f"{mean_own(e):.4f} (six-head only)"
    v = mean_val(e)
    return f"{v:.4f}" if np.isfinite(v) else "diverged"


def rank_rows(es: list[Scored], up: str = "", start: int = 0) -> list[list[str]]:
    """Ranking rows: place, linked model, seeds, mean validation loss, BA, AUPRC."""
    return [[str(start + i + 1), link(e, up), seeds_text(e.model.seeds), val_cell(e), *score_cells(e.score)]
            for i, e in enumerate(es)]


RANK_HEAD = ["#", "model · bands · setting", "seeds", "mean val. loss", "bal. acc. (mean ± SD)", "AUPRC (mean ± SD)"]


def method_key(e: Scored) -> tuple:
    """What makes a method: category, network, pooling, optimiser and aggregator (all in the name), bands and
    training leaves. The learning rate, weight decay and dropout are its settings, not part of it."""
    return (e.model.kind, e.model.name, e.model.bands, e.model.source)


def chosen_setting(es: list[Scored]) -> Scored | None:
    """One method's setting for every fold: the lowest mean validation loss (mean over seeds, then over the 5 folds).

    The professor's rule: a method (network + its settings) is the same on all folds. Ties go to the plan's
    setting, then to the label, never to a test score. A method with no comparable validation loss on this task
    (the six-head variety heads, against the variety CNNs) is chosen on its own loss, which compares among the
    method's own settings.
    """
    comp = [e for e in es if e.val is not None and np.isfinite(mean_val(e))]
    if comp:
        return min(comp, key=lambda e: (mean_val(e), not e.model.plan, e.model.label))
    own = [e for e in es if e.own_val is not None and np.isfinite(mean_own(e))]
    if own:
        return min(own, key=lambda e: (mean_own(e), not e.model.plan, e.model.label))
    plan = sorted((e for e in es if e.model.plan), key=lambda e: e.model.label)
    return plan[0] if plan else None


def method_order(e: Scored) -> tuple:
    """Display order of the methods, never by score: single-task first, 204 bands first, then by name."""
    return (e.model.kind == "moo", e.model.bands != "all", e.model.name, e.model.source)


def method_name(t: Task, e: Scored, up: str = "") -> str:
    """A method's name linked to its run folder's report, with the leaves it trained on when they differ."""
    src = ""
    if e.model.kind == "disease" and t.setting is not None and e.model.source != t.setting.source:
        src = f", trained on {LEAF_SET.get(e.model.source, e.model.source)}"
    return f"[{e.name}{src}]({up}{e.model.report})"


def settings_expected(m: Model) -> int:
    """How many settings a method chooses from: 18 for a single-task CNN, the learning-rate sweep for six heads."""
    if m.kind == "moo":
        return len(_grid().moo_sweep("sgd" if m.setting.startswith("SGD") else "adamw"))
    return len(numbered_settings()[0])


def n_settings(es: list[Scored]) -> int:
    """How many different settings a method's finished models cover (two folders of one setting count once)."""
    return len({e.model.setting for e in es})


def set1_groups(t: Task, kind: str | None = None) -> dict:
    """A task's finished models grouped by method (of one category, or all)."""
    groups: dict = {}
    for e in t.entries:
        if kind is None or e.model.kind == kind:
            groups.setdefault(method_key(e), []).append(e)
    return groups


def fixed_entries(t: Task, kind: str | None = None) -> list[Scored]:
    """A task's methods (of one category, or all), each at its chosen setting, in display order.

    Like set 2, a method shows only when every setting it chooses from has finished, so no page shows a choice
    made among part of the settings (set1_pending_line lists the rest)."""
    groups = set1_groups(t, kind)
    chosen = (chosen_setting(es) for es in groups.values() if n_settings(es) >= settings_expected(es[0].model))
    return sorted((e for e in chosen if e is not None), key=method_order)


def set1_pending_line(t: Task, kind: str | None = None) -> list[str]:
    """One line under a set-1 table: the methods not shown yet, with how many of their settings finished."""
    groups = set1_groups(t, kind)
    waiting = [(n_settings(es), settings_expected(es[0].model)) for es in groups.values()
               if n_settings(es) < settings_expected(es[0].model)]
    if not waiting:
        return []
    done, total = sum(w[0] for w in waiting), sum(w[1] for w in waiting)
    return [f"*Not shown yet: {len(waiting)} more methods, waiting for their settings to finish ({done} of {total} "
            f"settings done). Methods with no finished setting are not counted.*", ""]


def fixed_table(t: Task, entries: list[Scored], up: str = "") -> list[str]:
    """One task: chance, the references, then every method at its chosen setting, with BA and AUPRC."""
    rows = [["*chance*", "", "", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}"]]
    rows += [[f"*{r.name}*", "" if k[0] == MR.RULE else MR.BANDS_NAME[k[1]], "", "", "", *score_cells(r.score)]
             for k, r in t.refs.items()]
    rows += [[method_name(t, e, up), MR.BANDS_NAME[e.model.bands], e.model.setting, seeds_text(e.model.seeds),
              val_cell(e), *score_cells(e.score)] for e in entries]
    return table(["method", "bands", "chosen setting", "seeds", "mean val. loss", "bal. acc. (mean ± SD)",
                  "AUPRC (mean ± SD)"], rows)


def spread_cell(entries: list[Scored]) -> str:
    """Median and range of balanced accuracy over a task's methods."""
    if not entries:
        return ""
    v = np.array([e.score.ba for e in entries])
    return f"{np.median(v):.3f} ({v.min():.3f}–{v.max():.3f})"


def results_markdown(tasks: list[Task], n_models: int) -> str:
    """RESULTS.md (set 1): per task, every method at its chosen setting beside chance and the references."""
    rows = []
    for t in tasks:
        es = fixed_entries(t)
        rows.append([f"[{t.title}](#{anchor(t.title)})", f"{t.chance_ba:.3f} · {t.chance_ap:.3f}",
                     ref_cell(t, (MR.RULE, "all")), ref_cell(t, (MR.BASELINE, "all")),
                     ref_cell(t, (MR.BASELINE, "rgb")), str(len(es)), spread_cell(es)])
    lines = [
        "# Results, set 1: each method at one setting for all folds", "",
        "## Score per task", "",
        *table(["task", "chance", "variety-only rule", "logistic regression (204 bands)",
                "logistic regression (RGB)", "methods", "BA: median (range)"], rows), "",
    ]
    for t in tasks:
        lines += [f"## {t.title}", "", *fixed_table(t, fixed_entries(t)), "", *set1_pending_line(t)]
    return "\n".join(lines)


def anchor(title: str) -> str:
    """GitHub's heading anchor for a title."""
    a = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
    return a


def all_runs_markdown(tasks: list[Task], pending: list[Model]) -> str:
    """ALL_RUNS.md: every finished model of every task, ranked by mean validation loss, and what is unfinished."""
    lines = ["# Every model, ranked by validation loss", ""]
    for t in tasks:
        ranked, other = by_validation(t)
        lines += [f"## {t.title}", "", f"Chance: BA {t.chance_ba:.3f} · AUPRC {t.chance_ap:.3f}", "",
                  *table(RANK_HEAD, rank_rows(ranked) + rank_rows(other, start=len(ranked))), ""]
    lines += ["## Not finished", "",
              *table(["model · bands · setting", "folder", "fold files so far"],
                     [[m.label, f"`{m.path.relative_to(ROOT)}`", str(sum(map(len, m.seeds.values())))]
                      for m in pending]), ""]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Per-category RESULTS.md and CONFIGURATIONS.md
# --------------------------------------------------------------------------
FAMILY_TITLE = {"variety": "Variety", "disease": "Disease", "moo": "MOO (six-head models)"}
SETTINGS_TEXT = [
    "Setting numbers as on the category's `RESULTS.md` settings table (1 = the plan's; 2–18 the AdamW grid; six heads: "
    "the learning-rate sweep, AdamW 6 / 11 / 17 and SGD S5 / S11 / S17 / S23 / S29). A cell lists the settings "
    "finished with 5 seeds on all 5 folds; \"–\" means none yet.", ""]
LEAF_SET = {"all": "all 998", "all998": "all 998", "baco_chardonnay_vidal": "Baco + Chardonnay + Vidal", "Baco": "Baco only",
            "Chardonnay": "Chardonnay only", "Vidal": "Vidal only"}   # config "variety" -> words


def family_config_markdown(kind: str, models: list[Model]) -> str:
    """<category>/CONFIGURATIONS.md: which settings are finished for every model on the pages, from the run folders."""
    done = complete
    on_pages = {(s.source, s.task) for s in MR.SETTINGS}
    ms = [m for m in models if m.kind == kind and (kind != "disease" or (m.source, m.task) in on_pages)]
    nums = lambda sel: number_list({setting_number(m) for m in sel if done(m)}) or "–"   # noqa: E731
    lines = [f"# {FAMILY_TITLE[kind]}: configurations tested", "", *SETTINGS_TEXT]
    if kind == "variety":
        names = list(dict.fromkeys(m.name for m in sorted(ms, key=lambda m: m.name)))
        lines += ["## CNNs", "", *table(["model", "204 bands", "RGB"],
                                        [[n, *(nums([m for m in ms if m.name == n and m.bands == b]) for b in MR.BANDS)]
                                         for n in names]), ""]
    elif kind == "disease":
        names = list(dict.fromkeys(m.name for m in sorted(ms, key=lambda m: m.name)))
        labels = list(dict.fromkeys(LEAF_SET[s.source] for s in MR.SETTINGS))   # Baco, Chardonnay, Vidal, all 998
        for task in ("leafroll", "red_blotch"):
            lines += [f"## {MR.TASK_NAME[task]}", "",
                      *table(["model", *(f"{lb}, {MR.BANDS_NAME[b]}" for b in MR.BANDS for lb in labels)],
                             [[n, *(nums([m for m in ms if m.name == n and m.task == task and m.bands == b
                                          and LEAF_SET[m.source] == lb]) for b in MR.BANDS for lb in labels)]
                              for n in names]), ""]
    else:
        keys = [tuple(MR.moo_name(nw, opt, "ls").split(", ")[:2]) for nw in MR.NETWORKS for opt in MR.OPTIMIZERS]
        body = []
        for net, opt in keys:
            row = [net, opt]
            for b in MR.BANDS:
                sel = [m for m in ms if m.name.startswith(f"{net}, {opt},") and m.bands == b]
                n_done = sum(map(done, sel))
                row.append(f"{nums(sel)} ({n_done} of {len(MR.METHODS) * len(_grid().moo_sweep(opt.lower()))} models)")
            body.append(row)
        lines += ["## Six-head models", "", *table(["network", "optimiser", "204 bands", "RGB"], body), ""]
    if kind in ("variety", "disease"):
        lr = sorted(p.name for p in (FAMILIES[kind] / "logistic_regression" / "results").iterdir() if p.is_dir())
        lines += ["## Logistic regression", "",
                  *table(["run folder", "bands"], [[f"`{n}`", "RGB" if n.endswith("rgb") else "204 bands"] for n in lr]), ""]
    return "\n".join(lines)

def _grid():
    """tuning_grid/grid.py, imported here because tuning_grid/ is not on the path at the top."""
    import sys
    if str(ROOT / "tuning_grid") not in sys.path:
        sys.path.insert(0, str(ROOT / "tuning_grid"))
    import grid as G
    return G


def numbered_settings() -> tuple[list, list]:
    """The AdamW settings with the plan's first (settings 1-18) and the SGD settings (S1-S30)."""
    G = _grid()
    return [G.PLAN, *G.NEW], list(G.SGD_SETTINGS)


def setting_number(m: Model) -> str:
    """A model's setting as its number on the settings table: "1"-"18" (AdamW) or "S1"-"S30" (SGD)."""
    x = re.search(r"lr ([\d.e-]+), weight decay ([\d.e-]+), dropout ([\d.e-]+)", m.setting)
    if x is None:
        return "?"
    key = tuple(round(float(v), 8) for v in x.groups())
    adamw, sgd = numbered_settings()
    look = sgd if m.setting.startswith("SGD") else adamw
    hit = [k for k, st in enumerate(look) if tuple(round(v, 8) for v in st) == key]
    return ("S" if look is sgd else "") + str(hit[0] + 1) if hit else "?"


def number_list(nums: set) -> str:
    """Setting numbers as short ranges, e.g. {"1", "2", "3", "7"} -> "1–3, 7"; "S" numbers likewise."""
    out = []
    for pre in ("", "S"):
        v = sorted(int(n[len(pre):]) for n in nums if n != "?" and (n.startswith("S") == (pre == "S")))
        k = 0
        while k < len(v):
            e = k
            while e + 1 < len(v) and v[e + 1] == v[e] + 1:
                e += 1
            out.append(f"{pre}{v[k]}" if e == k else f"{pre}{v[k]}–{pre}{v[e]}")
            k = e + 1
    return ", ".join(out)


def grid_settings_section(moo: bool = False) -> list[str]:
    """The numbered settings tables: AdamW 1-18 (1 = the plan's); for the six-head page only the learning-rate
    sweep (grid.moo_sweep), AdamW and SGD (S1-S30 numbering)."""
    adamw, sgd_list = numbered_settings()
    head = ["setting", "learning rate", "weight decay", "dropout", ""]
    if not moo:
        rows = [[str(k + 1), f"{lr:g}", f"{wd:g}", f"{do:g}", "plan" if k == 0 else ""]
                for k, (lr, wd, do) in enumerate(adamw)]
        return ["### Settings", "", "AdamW:", "", *table(head, rows), ""]
    G = _grid()
    out = ["### Settings", ""]
    for opt, label, look, pre in (("adamw", "AdamW", adamw, ""), ("sgd", "SGD (momentum 0.9)", sgd_list, "S")):
        rows = [[f"{pre}{look.index(st) + 1}", f"{st[0]:g}", f"{st[1]:g}", f"{st[2]:g}"] for st in G.moo_sweep(opt)]
        out += [f"{label}:", "", *table(head[:4], rows), ""]
    return out


def variety_tried_rows(ms: list[Model]) -> list[list[str]]:
    """One row per variety CNN and band set: how many settings were trained, and which."""
    rows = []
    for (name, bands) in dict.fromkeys((m.name, m.bands) for m in sorted(ms, key=lambda m: (m.bands != "all", m.name))):
        mine = [m for m in ms if m.name == name and m.bands == bands]
        rows.append([name, MR.BANDS_NAME[bands], number_list({setting_number(m) for m in mine})])
    return rows


def _score_grid():
    """tuning_grid/score_grid.py, imported here (not at the top) because it imports this module."""
    import sys
    if str(ROOT / "tuning_grid") not in sys.path:
        sys.path.insert(0, str(ROOT / "tuning_grid"))
    import score_grid as SG
    return SG


def set2_table(t: Task, meta998, kind: str, with_task: bool = False) -> tuple[list[list[str]], str]:
    """Set 2 on one task for one kind (variety, disease or moo), the same rows as RESULTS_TUNED.md.

    :return: rows ([task,] method, bands, setting chosen per fold or why not ready, BA, AUPRC) and a summary
        "median BA (range), n of N ready".
    """
    rows, ba = [], []
    for _k, name, b, picks, sc in _score_grid().set2_rows(t, meta998, kinds=(kind,)):
        ready = not isinstance(sc, str)
        rows.append(([t.title] if with_task else []) + [name, MR.BANDS_NAME[b], picks if ready else sc,
                                                        *(score_cells(sc) if ready else ["", ""])])
        if ready:
            ba.append(sc.ba)
    summary = (f"{np.median(ba):.3f} ({min(ba):.3f}–{max(ba):.3f}), {len(ba)} of {len(rows)} ready" if ba
               else f"0 of {len(rows)} ready")
    return rows, summary


def variety_results_markdown(t: Task, models: list[Model], meta998) -> str:
    """variety_classification/RESULTS.md: what was tried, set 1 (one setting per method, ranked by validation
    loss, 204 bands and RGB), set 2 (the grid tuned per fold), then every model at every setting."""
    ms = [m for m in models if m.kind == "variety" and complete(m)]
    es = [e for e in t.entries if e.model.kind == "variety"]
    refs = {k: r for k, r in t.refs.items()}
    head = ["model", "bands", "setting", "seeds", "mean val. loss", "bal. acc. (mean ± SD)", "AUPRC (mean ± SD)"]
    chance = ["*chance*", "", "", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}"]

    def ref_row(bands: str, width: int) -> list[str]:
        r = refs[(MR.BASELINE, bands)]
        return [f"*{r.name}*", MR.BANDS_NAME[bands], *[""] * (width - 4), *score_cells(r.score)]

    def row(e: Scored) -> list[str]:
        return [f"[{e.name}](../{e.model.report})", MR.BANDS_NAME[e.model.bands], e.model.setting,
                seeds_text(e.model.seeds), val_cell(e), *score_cells(e.score)]

    lines = [
        "# Variety: results", "",
        "## What was tried", "",
        *grid_settings_section(),
        "- **Networks:** the small CNN and the small ResNet (`helpers/backbones.py`), each plain, with ECA "
        "(channel attention) or with CBAM (channel + spatial attention); 6 backbones.",
        "- **Pooling over the leaf:** mean pooling or attention pooling; 6 backbones × 2 = 12 CNNs.",
        "- **Bands:** all 204 bands (each pixel SNV-normalised) or RGB (the bands nearest 640, 550 and 460 nm, each "
        "pixel's r, g, b normalised).",
        "- **Plan setting** (setting 1; every CNN, both band sets): AdamW, learning rate 0.001, weight decay 0.01, dropout 0.5.",
        "- **AdamW grid** (every CNN, both poolings, 204 bands and RGB; `tuning_grid/`): learning rate 0.0003 / "
        "0.001 / 0.003 × weight decay 0.0001 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 settings other than the plan's (settings 2–18).",
        "- **The same for every CNN:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 "
        "epochs, stopping early on the validation row's loss (patience 15); cross-entropy; 5 seeds (0–4).",
        "- **Logistic regression:** the leaf's mean spectrum (204 numbers, or 3 on RGB), standardised, L2 with "
        "balanced class weights; C from 1e-5 to 1e3, chosen on each fold's validation row.",
        "- **Six-head models** also have variety heads; their loss is not comparable, so they are on "
        "[../moo_single_task_learning/RESULTS.md](../moo_single_task_learning/RESULTS.md), not here.", "",
        *table(["CNN", "bands", "settings trained"], variety_tried_rows(ms)), "",
        "## Set 1: one setting per method, the same on every fold", ""]
    set1 = fixed_entries(t, "variety")
    for bands in ("all", "rgb"):
        ranked = sorted((e for e in set1 if e.model.bands == bands), key=lambda e: (mean_val(e), e.model.label))
        lines += [f"### {MR.BANDS_NAME[bands]}", "",
                  *table(["#", *head], [["", *chance], ["", *ref_row(bands, len(head))]]
                         + [[str(i + 1), *row(e)] for i, e in enumerate(ranked)]), ""]
    lines += set1_pending_line(t, "variety")
    lines += [
        "## Set 2: the grid, tuned per fold", "",
        *table(["model", "bands", "setting chosen per fold (F = fold)", "bal. acc. (mean ± SD)", "AUPRC (mean ± SD)"],
               [["*chance*", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}"],
                ref_row("all", 5), ref_row("rgb", 5)] + set2_table(t, meta998, "variety")[0]), "",
        "## All results", "",
        *table(head, [chance, ref_row("all", len(head)), ref_row("rgb", len(head))]
               + [row(e) for e in sorted(es, key=lambda e: (e.model.bands != "all", e.name, mean_val(e)))]), ""]
    return "\n".join(lines)





def disease_tried_rows(ms: list[Model]) -> list[list[str]]:
    """One row per disease CNN and band set: the leaf sets it trained on, and its settings on each."""
    rows = []
    for (name, bands) in dict.fromkeys((m.name, m.bands) for m in sorted(ms, key=lambda m: (m.bands != "all", m.name))):
        mine = [m for m in ms if m.name == name and m.bands == bands]
        # "all" (pooled red blotch) and "all998" (pooled leafroll) are both the 998 pooled leaves
        labels = list(dict.fromkeys(LEAF_SET[s] for s in LEAF_SET if any(m.source == s for m in mine)))
        nums = {lb: number_list({setting_number(m) for m in mine if LEAF_SET[m.source] == lb}) for lb in labels}
        by = {}   # leaf sets that share the same settings
        for lb in labels:
            by.setdefault(nums[lb], []).append(lb)
        rows.append([name, MR.BANDS_NAME[bands], ", ".join(labels),
                     next(iter(by)) if len(by) == 1 else "; ".join(f"{n} on {', '.join(v)}" for n, v in by.items())])
    return rows


def band_pairs(t: Task) -> list[tuple[str, Scored | None, Scored | None]]:
    """A task's set-1 disease methods paired across band sets: (name, 204-band entry, RGB entry), by name.

    A method is the network + pooling + training leaves; each band set keeps its own chosen setting (set 1),
    so the pair compares the two inputs at their own best validation loss, never by test score.
    """
    pairs: dict = {}
    for e in fixed_entries(t, "disease"):
        pairs.setdefault((e.model.name, e.model.source), {})[e.model.bands] = e
    out = []
    for (name, source), d in sorted(pairs.items()):
        if t.setting is not None and source != t.setting.source:
            name += f", trained on {LEAF_SET.get(source, source)}"
        out.append((name, d.get("all"), d.get("rgb")))
    return out


def delta_cell(a: float | None, b: float | None) -> str:
    """204 bands minus RGB, signed, three decimals; blank when either is missing."""
    return "" if a is None or b is None or a != a or b != b else f"{a - b:+.3f}"


def band_compare_table(t: Task) -> list[str]:
    """One task, set 1: each method's BA and AUPRC on 204 bands beside RGB, and the difference."""
    def cells(s: Scored | None) -> tuple[str, str]:
        return ("", "") if s is None else tuple(score_cells(s.score))

    def num(s: Scored | None, k: str) -> float | None:
        return None if s is None else getattr(s.score, k)

    rows = [["*chance*", f"{t.chance_ba:.3f}", f"{t.chance_ba:.3f}", "", f"{t.chance_ap:.3f}", f"{t.chance_ap:.3f}", ""]]
    rule = t.refs.get((MR.RULE, "all"))
    if rule is not None:   # needs no spectra: the same on both inputs
        ba, ap = cells(rule)
        rows.append([f"*{rule.name}*", ba, ba, "", ap, ap, ""])
    lr = (t.refs.get((MR.BASELINE, "all")), t.refs.get((MR.BASELINE, "rgb")))
    if lr[0] is not None or lr[1] is not None:
        rows.append(["*logistic regression*", cells(lr[0])[0], cells(lr[1])[0], delta_cell(num(lr[0], "ba"), num(lr[1], "ba")),
                     cells(lr[0])[1], cells(lr[1])[1], delta_cell(num(lr[0], "ap"), num(lr[1], "ap"))])
    for name, a, r in band_pairs(t):
        rows.append([name, cells(a)[0], cells(r)[0], delta_cell(num(a, "ba"), num(r, "ba")),
                     cells(a)[1], cells(r)[1], delta_cell(num(a, "ap"), num(r, "ap"))])
    return table(["method", "BA, 204 bands", "BA, RGB", "Δ BA", "AUPRC, 204 bands", "AUPRC, RGB", "Δ AUPRC"], rows)


def band_summary_row(t: Task) -> list[str]:
    """One task: logistic regression and the CNNs' median BA on each input, and how many CNNs did better on 204."""
    ps = [(a, r) for _, a, r in band_pairs(t) if a is not None and r is not None]
    med = (lambda v: f"{np.median(v):.3f}" if v else "")
    wins = sum(a.score.ba > r.score.ba for a, r in ps)
    lr = (ref_cell(t, (MR.BASELINE, "all")).split(" · ")[0], ref_cell(t, (MR.BASELINE, "rgb")).split(" · ")[0])
    return [f"[{t.title}](#{anchor(t.title)})", f"{t.chance_ba:.3f}", lr[0], lr[1],
            med([a.score.ba for a, _ in ps]), med([r.score.ba for _, r in ps]),
            f"{wins} of {len(ps)}" if ps else ""]


def disease_results_markdown(tasks: list[Task], models: list[Model], meta998) -> str:
    """disease_classification/RESULTS.md: set 1 first as the main result (204 bands vs RGB, one setting per
    method), then set 1 in full (ranked by validation loss within each band set), set 2 (the grid tuned per fold,
    kept for reference), what was tried, and every model. The 204-vs-RGB-first layout was asked for 2026-12-27."""
    on_pages = {(s.source, s.task) for s in MR.SETTINGS}   # not the 748-leaf or Baco + Chardonnay + Vidal runs
    ms = [m for m in models if m.kind == "disease" and complete(m) and (m.source, m.task) in on_pages]
    ts = [t for t in tasks if t.setting is not None]   # every disease task, with its references, even before models finish
    head = ["#", "method", "bands", "setting", "seeds", "mean val. loss", "bal. acc. (mean ± SD)", "AUPRC (mean ± SD)"]

    def refs(t: Task) -> list[list[str]]:
        out = [["", "*chance*", "", "", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}"]]
        return out + [["", f"*{r.name}*", "" if k[0] == MR.RULE else MR.BANDS_NAME[k[1]], "", "", "",
                       *score_cells(r.score)] for k, r in t.refs.items()]

    def row(t: Task, e: Scored, rank: str = "") -> list[str]:
        return [rank, method_name(t, e, "../"), MR.BANDS_NAME[e.model.bands], e.model.setting,
                seeds_text(e.model.seeds), val_cell(e), *score_cells(e.score)]

    def ranked(es: list[Scored]) -> list[Scored]:
        return sorted(es, key=lambda e: (mean_val(e), e.model.label))

    def top_cell(t: Task, es: list[Scored]) -> str:
        if not es:
            return ""
        e = ranked(es)[0]
        return f"{e.name}: {e.score.ba:.3f} · {e.score.ap:.3f}"

    set2 = {t.title: set2_table(t, meta998, "disease", with_task=True) for t in ts}
    summary = []
    for t in ts:
        s1 = [e for e in fixed_entries(t, "disease")]
        summary.append([t.title, f"{t.chance_ba:.3f} · {t.chance_ap:.3f}", ref_cell(t, (MR.RULE, "all")),
                        ref_cell(t, (MR.BASELINE, "all")),
                        top_cell(t, [e for e in s1 if e.model.bands == "all"]),
                        top_cell(t, [e for e in s1 if e.model.bands == "rgb"]),
                        set2[t.title][1]])
    tried = [
        "## What was tried", "",
        *grid_settings_section(),
        "- **Networks:** the small CNN and the small ResNet (`helpers/backbones.py`), each plain, with ECA "
        "(channel attention) or with CBAM (channel + spatial attention); 6 backbones.",
        "- **Pooling over the leaf:** mean pooling or attention pooling; 6 backbones × 2 = 12 CNNs.",
        "- **Bands:** all 204 bands (each pixel SNV-normalised) or RGB (the bands nearest 640, 550 and 460 nm, each "
        "pixel's r, g, b normalised).",
        "- **Leaves trained on:** one variety at a time (Baco, Chardonnay, Vidal; Cab Franc has too few positives), "
        "or pooled: all 998 leaves, trained and scored, for both diseases (pooled leafroll keeps Cab Franc, which has "
        "1 leafroll leaf in 250).",
        "- **Plan setting** (setting 1; every CNN, every leaf set, 204 bands and RGB): AdamW, learning rate 0.001, "
        "weight decay 0.01, dropout 0.5.",
        "- **AdamW grid** (`tuning_grid/`; every CNN, both poolings, every leaf set, 204 bands and RGB): learning "
        "rate 0.0003 / 0.001 / 0.003 × weight decay 0.0001 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 settings other "
        "than the plan's (settings 2–18).",
        "- **The same for every CNN:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 "
        "epochs, stopping early on the validation row's loss (patience 15); class-weighted cross-entropy; 5 seeds.",
        "- **Logistic regression:** the leaf's mean spectrum (204 numbers, or 3 on RGB), standardised, L2 with "
        "balanced class weights; C from 1e-5 to 1e3, chosen on each fold's validation row.", "",
        *table(["CNN", "bands", "leaves trained on", "settings trained"], disease_tried_rows(ms)), ""]
    lines = [
        "# Disease: results", "",
        "Main result: **set 1** (each method at one setting for every fold, the one with the lowest mean "
        "validation loss), comparing **204 bands with RGB** (pseudo-RGB from the bands nearest 640, 550 and "
        "460 nm). Each band set picks its own setting. Set 2 (tuned per fold) is further down, for reference.", "",
        "Contents: [204 bands vs RGB](#main-result-set-1-204-bands-vs-rgb) · "
        "[set 1 in full](#set-1-in-full-ranked-by-validation-loss) · "
        "[set 2](#set-2-the-grid-tuned-per-fold-for-reference) · [what was tried](#what-was-tried) · "
        "[all results](#all-results)", "",
        "## Main result, set 1: 204 bands vs RGB", "",
        "BA = balanced accuracy, mean ± SD over the 5 seeds. CNNs: the 12 CNNs (6 backbones × 2 poolings) trained "
        "on that task's leaves. Δ = 204 bands − RGB.", "",
        *table(["task", "chance", "logistic regression, 204 bands", "logistic regression, RGB",
                "CNNs, median BA, 204 bands", "CNNs, median BA, RGB", "CNNs better on 204 bands"],
               [band_summary_row(t) for t in ts]), ""]
    for t in ts:
        lines += [f"### {t.title}", "", *band_compare_table(t), "", *set1_pending_line(t, "disease")]
    lines += [
        "## Set 1 in full, ranked by validation loss", "",
        "Each band set ranked by mean validation loss (never by test score), with the setting each method chose.", "",
        *table(["task", "chance", "variety-only rule", "logistic regression (204 bands)", "set 1, top (204 bands)",
                "set 1, top (RGB)", "set 2, BA median (range)"], summary), ""]
    for t in ts:
        es = fixed_entries(t, "disease")
        body = refs(t)
        for bands in ("all", "rgb"):
            body += [row(t, e, str(i + 1)) for i, e in enumerate(ranked([e for e in es if e.model.bands == bands]))]
        lines += [f"### {t.title} (set 1 in full)", "", *table(head, body), ""]
    lines += [
        "## Set 2: the grid, tuned per fold (for reference)", "",
        "Kept in case it is needed: the setting is chosen on each fold's own validation row, so a method can use "
        "a different setting on each fold.", "",
        *table(["task", "method", "bands", "setting chosen per fold (F = fold)", "bal. acc. (mean ± SD)", "AUPRC (mean ± SD)"],
               [r for t in ts for r in set2[t.title][0]]), "",
        *tried,
        "## All results", ""]
    for t in ts:
        es = sorted((e for e in t.entries if e.model.kind == "disease"),
                    key=lambda e: (e.model.bands != "all", e.name, e.model.source, mean_val(e)))
        lines += [f"### {t.title}", "", *table(head[1:], [r[1:] for r in refs(t)] + [row(t, e)[1:] for e in es]), ""]
    return "\n".join(lines)


def moo_tried_rows(ms: list[Model]) -> list[list[str]]:
    """One row per six-head network, optimiser and band set: settings and methods trained."""
    rows = []
    keys = dict.fromkeys((m.name.split(",")[0], m.name.split(", ")[1], m.bands)
                         for m in sorted(ms, key=lambda m: (m.bands != "all", m.name)))
    for net, opt, bands in keys:
        mine = [m for m in ms if m.name.startswith(f"{net}, {opt},") and m.bands == bands]
        what = number_list({setting_number(m) for m in mine})
        five = sum(sorted(map(len, m.seeds.values())) == [5] * 5 for m in mine)
        rows.append([net, opt, MR.BANDS_NAME[bands], what, str(len({m.path.name for m in mine})),
                     f"{len(mine)} models; {five} with 5 seeds on every fold"])
    return rows





def moo_results_markdown(tasks: list[Task], models: list[Model], meta998) -> str:
    """moo_single_task_learning/RESULTS.md: what was tried, a summary, set 1 per task (one setting per method,
    ranked by validation loss within each band set), set 2 (each method tuned per fold), then every model."""
    ms = [m for m in models if m.kind == "moo" and complete(m)]
    # Leafroll here is the six-head head on all 998 leaves, Cab Franc included (the user's choice, 2026-12-08);
    # the 748-leaf pooled leafroll (Cab Franc left out) stays on the other pages.
    moo_settings = [st for _ck, _title, st in MR.MOO_TASKS]
    ts = [t for t in tasks if any(t.setting is st for st in moo_settings)]   # the six-head tasks, even before models finish
    head = ["#", "method", "bands", "setting", "seeds", "mean val. loss", "bal. acc. (mean ± SD)", "AUPRC (mean ± SD)"]

    def refs(t: Task) -> list[list[str]]:
        out = [["", "*chance*", "", "", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}"]]
        return out + [["", f"*{r.name}*", "" if k[0] == MR.RULE else MR.BANDS_NAME[k[1]], "", "", "",
                       *score_cells(r.score)] for k, r in t.refs.items()]

    def row(t: Task, e: Scored, rank: str = "") -> list[str]:
        return [rank, method_name(t, e, "../"), MR.BANDS_NAME[e.model.bands], e.model.setting,
                seeds_text(e.model.seeds), val_cell(e), *score_cells(e.score)]

    def ranked(es: list[Scored]) -> list[Scored]:
        # six-head models only here, so the variety heads' own loss ranks them among themselves
        return sorted(es, key=lambda e: (mean_val(e) if e.val is not None else mean_own(e), e.model.label))

    def top_cell(es: list[Scored]) -> str:
        if not es:
            return "–"
        e = ranked(es)[0]
        return f"{e.name}: {e.score.ba:.3f} · {e.score.ap:.3f}"

    set2 = {t.title: set2_table(t, meta998, "moo") for t in ts}
    summary = []
    for t in ts:
        s1 = fixed_entries(t, "moo")
        summary.append([t.title, f"{t.chance_ba:.3f} · {t.chance_ap:.3f}", ref_cell(t, (MR.RULE, "all")),
                        ref_cell(t, (MR.BASELINE, "all")),
                        top_cell([e for e in s1 if e.model.bands == "all"]),
                        top_cell([e for e in s1 if e.model.bands == "rgb"]),
                        set2[t.title][1]])
    lines = [
        "# MOO (six-head models): results", "",
        "## What was tried", "",
        *grid_settings_section(moo=True),
        "- **One network, six outputs:** four variety heads, red blotch and leafroll, on a shared backbone; every "
        "head trains and is scored on all 998 leaves (leafroll keeps Cab Franc, which has 1 leafroll leaf in 250).",
        "- **Networks:** the small CNN and the small ResNet, attention pooling.",
        "- **Methods (how the six gradients are combined):** LS (plain sum), MGDA, MGDA-GN, MGDA-LN, MGDA-LGN, "
        "SVD-PGA, OSNMF-PGA, UPGrad.",
        "- **Bands:** all 204 bands and RGB.",
        "- **AdamW:** weight decay 0.1 and dropout 0.25 fixed; learning rate 0.0003 / 0.001 / 0.003 (settings 6, 11, 17).",
        "- **SGD** (momentum 0.9): weight decay 0.005 and dropout 0.25 fixed; learning rate 0.001 / 0.003 / 0.01 / "
        "0.03 / 0.1 (settings S5, S11, S17, S23, S29).",
        "- **Why these are fixed:** across the full grid (AdamW settings 1–18, SGD S1–S30, seed 0), dropout 0.25 had "
        "the lowest validation loss most often with both optimisers, and weight decay 0.005 with SGD; AdamW's weight "
        "decay was a near-tie (0.1 had the smallest median excess loss). The other settings' runs stay on disk.",
        "- **Seeds:** 5 per setting.",
        "- **Checkpoint:** one for every task: the epoch with the lowest summed validation loss of all six heads, so "
        "each model is one network for all tasks. (Training also saves each task's own best epoch; not used here.)",
        "- **The same for every model:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 "
        "epochs, early stopping with patience 15; class-weighted cross-entropy per head.", "",
        *table(["network", "optimiser", "bands", "settings trained", "methods", "models"], moo_tried_rows(ms)), "",
        "## Summary", "",
        *table(["task", "chance", "variety-only rule", "logistic regression (204 bands)", "set 1, top (204 bands)",
                "set 1, top (RGB)",
                "set 2, BA median (range)"], summary), "",
        "## Set 1: one setting per method, the same on every fold", ""]
    for t in ts:
        es = fixed_entries(t, "moo")
        body = refs(t)
        for bands in ("all", "rgb"):
            body += [row(t, e, str(i + 1)) for i, e in enumerate(ranked([e for e in es if e.model.bands == bands]))]
        lines += [f"### {t.title}", "", *table(head, body), "", *set1_pending_line(t, "moo")]
    lines += [
        "## Set 2: each method tuned per fold", ""]
    for t in ts:
        lines += [f"### {t.title}", "",
                  *table(["method", "bands", "setting chosen per fold (F = fold)", "bal. acc. (mean ± SD)",
                          "AUPRC (mean ± SD)"], set2[t.title][0]), ""]
    lines += ["## All results", ""]
    for t in ts:
        es = sorted((e for e in t.entries if e.model.kind == "moo"),
                    key=lambda e: (e.model.bands != "all", e.name, mean_val(e) if e.val is not None else np.inf,
                                   e.model.label))
        lines += [f"### {t.title}", "", *table(head[1:], [r[1:] for r in refs(t)] + [row(t, e)[1:] for e in es]), ""]
    return "\n".join(lines)


def main() -> None:
    """Score every model -> each run folder's reports, RESULTS.md, ALL_RUNS.md and each category's two pages."""
    log = get_logger("report_runs")
    device = get_device()
    meta998 = MR.load_dataset()[0]
    tasks = build_tasks(meta998, device)
    models = find_models()
    scored = score_all(models, tasks, meta998)
    n_folders = folder_reports(models, scored, meta998)
    finished = [m for m in models if complete(m)]
    OUT.write_text(results_markdown(tasks, len(finished)))
    ALL_OUT.write_text(all_runs_markdown(tasks, [m for m in models if m.seeds and not complete(m)]))
    for kind, folder in FAMILIES.items():
        page = (variety_results_markdown(next(t for t in tasks if t.setting is None), models, meta998) if kind == "variety"
                else disease_results_markdown(tasks, models, meta998) if kind == "disease"
                else moo_results_markdown(tasks, models, meta998))
        (folder / "RESULTS.md").write_text(page)
        (folder / "CONFIGURATIONS.md").write_text(family_config_markdown(kind, models))
    log.info("[saved] RESULTS.md, ALL_RUNS.md, 3 category RESULTS.md + CONFIGURATIONS.md and %d run folders' reports "
             "(%d finished models)", n_folders, len(finished))


if __name__ == "__main__":
    main()
