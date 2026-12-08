"""Build RESULTS.md (set 1: each method at the one setting with the lowest validation loss), ALL_RUNS.md and every run folder's report."""
from __future__ import annotations

import json
import re
import warnings
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch

import make_results as MR   # panels, resamples and scores: a number here equals the same number in COMPARISONS.md
from helpers.log import get_logger
from helpers.pca_common import VARIETIES, get_device
from helpers.report_tables import FOLDS as FOLD_NAMES, cell as fmt, fold_note, table
from scoring import all_metrics   # the disease folder's yes/no metrics (imported through make_results' path)

ROOT = MR.ROOT
OUT, ALL_OUT = ROOT / "RESULTS.md", ROOT / "ALL_RUNS.md"
# Each category folder gets its own RESULTS.md and CONFIGURATIONS.md (asked for 2026-12-07), its models only.
FAMILIES = {"variety": ROOT / "variety_classification", "disease": ROOT / "disease_classification",
            "moo": ROOT / "moo_single_task_learning"}
PLAN_ADAMW = (0.001, 0.01, 0.5)                  # lr, weight decay, dropout of the plan's runs
GRID_NAME = re.compile(r"_(lr|wd|dropout)\d")    # a tuning-grid folder has one of these in its name
VARIETY_TASK = "Variety (4 classes), all 998 leaves"
# Added 2026-12-02 at the user's request: leafroll on all 998 leaves, Cab Franc included (1 leafroll leaf in 250).
# Not in the plan. Only the six-head models predicted Cab Franc leaves for leafroll (their leafroll head scores every
# leaf, though Cab Franc was masked in its loss); the single-task leafroll CNNs never saw or scored Cab Franc.
# Logistic regression and the rule are refitted with Cab Franc in. Cab Franc is almost all negative, so telling the
# variety apart raises every score here.
LEAFROLL_ALL = MR.Setting("leafroll", "pooled, all 998 leaves, Cab Franc included (extra; six-head models only)",
                          "all_with_cab_franc", tuple(VARIETIES))
ALL_SETTINGS = [*MR.SETTINGS[:MR.SETTINGS.index(MR.LEAFROLL_POOLED) + 1], LEAFROLL_ALL,
                *MR.SETTINGS[MR.SETTINGS.index(MR.LEAFROLL_POOLED) + 1:]]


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
    P: np.ndarray                    # ensemble on the panel's leaves, (n,) or (n, K)
    val: np.ndarray | None = None    # (5 folds,) seed 0's validation loss, the one selection uses; None if not comparable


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


def with_cab_franc_baseline(meta998, y: np.ndarray, device: torch.device, bands: str) -> np.ndarray:
    """Logistic regression (the shared recipe) fitted and scored on all 998 leaves, out of fold, (998,)."""
    fold = MR.disease_lr.fold_of(meta998)
    feats = MR.disease_lr.load_features("all", device, bands)
    p = np.full(len(y), np.nan)
    for k in MR.FOLDS:
        tr, va, te = MR.disease_lr.fold_split(fold, k)
        p[te] = MR.disease_lr.baseline_fold(feats, y, tr, va, te)
    return p


def with_cab_franc_rule(meta998, y: np.ndarray) -> np.ndarray:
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
        var.refs[(MR.BASELINE, b)] = Scored(None, MR.BASELINE, MR.score_model(vp, P), P[0])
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
        if s is LEAFROLL_ALL:
            for b in MR.BANDS:
                P = with_cab_franc_baseline(meta998, y, device, b)
                t.refs[(MR.BASELINE, b)] = Scored(None, MR.BASELINE, MR.score_model(panel, P[None]), P)
            P = with_cab_franc_rule(meta998, y)
            t.refs[(MR.RULE, "all")] = Scored(None, MR.RULE, MR.score_model(panel, P[None]), P)
            tasks.append(t)
            continue
        meta = MR.disease_lr.load_meta(s.source)
        to998 = MR.positions(meta998, meta)
        for b in MR.BANDS:
            if (s.source, s.task, b) not in base:
                p = np.full(MR.N_LEAVES, np.nan)
                p[to998] = MR.disease_lr.run_baselines(meta, MR.disease_lr.load_features(s.source, device, b),
                                                       [s.task])[s.task]
                base[(s.source, s.task, b)] = p
            P = base[(s.source, s.task, b)][panel.idx]
            t.refs[(MR.BASELINE, b)] = Scored(None, MR.BASELINE, MR.score_model(panel, P[None]), P)
        if s.pooled:
            if (s.source, s.task) not in rules:
                p = np.full(MR.N_LEAVES, np.nan)
                p[to998] = MR.variety_rule(meta, s.task)
                rules[(s.source, s.task)] = p
            P = rules[(s.source, s.task)][panel.idx]
            t.refs[(MR.RULE, "all")] = Scored(None, MR.RULE, MR.score_model(panel, P[None]), P)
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
                    models.append(Model("disease", folder, run, MR.cnn_name(c["backbone"], run.name), c["bands"], text,
                                        not GRID_NAME.search(folder.name), source=c["variety"], task=run.parent.name))
    for folder in sorted(p for p in MR.MOO.iterdir() if (p / "config.json").exists()):
        c = flat_config(folder)
        cfg = json.loads((folder / "config.json").read_text())
        opt, net = c["optimizer"], c["backbone"]
        bands = "rgb" if folder.name.startswith(f"{net}_{opt}_rgb") else "all"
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
    """A model's predictions over the 998 leaves, as the mean over the seeds that finished each fold.

    :return: {key: (998, *shape) ensemble, NaN where untested}, {key: (5,) seed 0's validation loss per fold}.
    """
    keys = {"variety": [("prob", "val_loss")], "disease": [("prob", "val_loss")],
            "moo": [(f"prob_{c}", f"val_loss_{c}") for c in MR.MOO_CHECKPOINTS]}[m.kind]
    shape = {"variety": (4,), "disease": (), "moo": (6,)}[m.kind]
    stack = {k: np.full((len(MR.SEEDS), MR.N_LEAVES, *shape), np.nan) for k, _ in keys}
    val = {k: np.full(5, np.nan) for k, _ in keys}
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
                if s == 0:
                    v = np.asarray(d[vk], dtype=float)
                    val[pk][k] = np.nanmin(v) if np.isfinite(v).any() else np.inf   # a diverged run is the worst
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)   # leaves no seed tested: NaN, as wanted
        return {k: np.nanmean(v, 0) for k, v in stack.items()}, val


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
        if m.source == "baco_chardonnay_vidal" and m.task == "leafroll":   # leafroll never uses Cab Franc anyway
            out.append((by_setting[MR.LEAFROLL_POOLED], "prob", None, True))
        return out
    out = []
    for task, _title, setting in MR.MOO_TASKS:
        t = tasks[0] if setting is None else by_setting[setting]
        out.append((t, f"prob_{task}", MR.MOO_CHECKPOINTS[task], setting is not None))
        if setting is MR.LEAFROLL_POOLED:   # the same head on all 998 leaves; selection among six-head models only
            out.append((by_setting[LEAFROLL_ALL], f"prob_{task}", MR.MOO_CHECKPOINTS[task], True))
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
                to998[m.source] = MR.positions(meta998, MR.disease_lr.load_meta(m.source))
            idx = to998[m.source]
        else:
            idx = np.arange(MR.N_LEAVES)
        done = len(m.seeds) == 5
        pred, val = read_model(m, idx, paths) if done else (None, None)
        for t, key, heads, comparable in model_tasks(m, tasks):
            if not done:
                out[m.path].append((t, f"in progress ({sum(map(len, m.seeds.values()))} fold files, "
                                       f"{len(m.seeds)} of 5 folds)"))
                continue
            P = pred[key][t.panel.idx]
            if heads is not None:
                P = P[:, heads]
                P = P[:, 0] if len(heads) == 1 else P
            if not np.isfinite(P).all():
                out[m.path].append((t, "diverged (no prediction for some leaves)"))
                continue
            sc = Scored(m, m.name, MR.score_model(t.panel, P[None]), P, val[key] if comparable else None)
            t.entries.append(sc)
            out[m.path].append((t, sc))
    return out


def sub_metric(t: Task, P: np.ndarray, mask: np.ndarray) -> tuple[float, float]:
    """Balanced accuracy and AUPRC on a subset of a task's leaves (point values)."""
    sub = MR.Panel(idx=t.panel.idx[mask], y=t.panel.y[torch.tensor(mask, device=t.panel.y.device)],
                   n_classes=t.panel.n_classes, w=None)
    ba, _au, ap = MR.metric_triple(sub, torch.tensor(P[mask], dtype=torch.float64, device=t.panel.y.device))
    return ba.item(), ap.item()


# --------------------------------------------------------------------------
# Per-folder reports
# --------------------------------------------------------------------------
def counts(t: Task) -> str:
    """"(637 + / 361 −)" for a disease task, "(998 leaves)" for variety."""
    if not t.binary:
        return f"({len(t.panel.idx)} leaves)"
    pos = int(t.panel.y.sum())
    return f"({pos} + / {len(t.panel.idx) - pos} −)"


def score_cells(sc: MR.Score) -> list[str]:
    """Balanced accuracy, AUPRC and AUC with intervals."""
    return [fmt(sc.ba, sc.ba_ci), fmt(sc.ap, sc.ap_ci), fmt(sc.auc, sc.auc_ci)]


def fold_cells(t: Task, s: Scored, fold: np.ndarray) -> list[str]:
    """Each fold's balanced accuracy · AUPRC."""
    out = []
    for k in MR.FOLDS:
        ba, ap = sub_metric(t, s.P, fold == k)
        out.append(f"{ba:.3f} · {ap:.3f}")
    return out


def task_section(t: Task, rows: list, bands: str, fold: np.ndarray, varieties: np.ndarray) -> list[str]:
    """One task in a run folder's final_report.md: references, then this folder's models, then per variety."""
    head = ["model", "bal. acc. [95% CI]", "AUPRC [95% CI]", "AUC [95% CI]",
            *[f"{f}: BA · AUPRC" for f in FOLD_NAMES]]
    body = [["*chance*", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}", "0.500", *[""] * 5]]
    refs = [t.refs[k] for k in ((MR.RULE, "all"), (MR.BASELINE, bands)) if k in t.refs]
    for r in refs:
        body.append([f"*{r.name}" + (f" ({MR.BANDS_NAME[bands]})*" if r.name == MR.BASELINE else "*"),
                     *score_cells(r.score), *fold_cells(t, r, fold)])
    for name, s in rows:
        if isinstance(s, Scored):
            body.append([f"**{name}**", *score_cells(s.score), *fold_cells(t, s, fold)])
        else:
            body.append([f"**{name}**", s, *[""] * 7])
    lines = [f"## {t.title} {counts(t)}", "", *table(head, body), "",
             fold_note(sorted(set(varieties)))]
    scored = [(n, s) for n, s in rows if isinstance(s, Scored)]
    vs = sorted(set(varieties))
    if t.binary and len(vs) > 1 and scored:
        prow = [[f"*{r.name}*", *(" · ".join(f"{x:.3f}" for x in sub_metric(t, r.P, varieties == v)) for v in vs)]
                for r in refs]
        prow += [[f"**{n}**", *(" · ".join(f"{x:.3f}" for x in sub_metric(t, s.P, varieties == v)) for v in vs)]
                 for n, s in scored]
        lines += ["", "Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties "
                  "apart; within one variety the variety-only rule scores exactly chance):", "",
                  *table(["model", *vs], prow)]
    return lines + [""]


def binary_metric_rows(t: Task, rows: list) -> list[str]:
    """Every yes/no metric with its interval, then the confusion counts."""
    y = t.panel.y.double()
    mets, cnt = [], []
    for name, s in rows:
        if not isinstance(s, Scored):
            continue
        m = all_metrics(torch.tensor(s.P, dtype=torch.float64, device=y.device), y, t.panel.w)
        mets.append([name, *(fmt(m[k], m[k + "_ci95"]) for k in ("accuracy", "sensitivity", "specificity",
                                                                    "precision", "f1"))])
        cnt.append([name, *(f"{m[k]:.0f}" for k in ("tp", "fn", "fp", "tn"))])
    return (table(["model", "accuracy [95% CI]", "sensitivity [95% CI]", "specificity [95% CI]",
                   "precision [95% CI]", "F1 [95% CI]"], mets)
            + ["", "Confusion counts (P ≥ 0.5 called positive):", "",
               *table(["model", "true +, called +", "true +, called −", "true −, called +", "true −, called −"], cnt)])


def variety_metric_rows(t: Task, rows: list) -> list[str]:
    """Accuracy with its interval, per-variety recall and precision, and the confusion matrix."""
    y = t.panel.y
    acc, per, conf = [], [], []
    for name, s in rows:
        if not isinstance(s, Scored):
            continue
        pred = torch.tensor(s.P, device=y.device).argmax(-1)
        hit = (pred == y).double()
        boot = (t.panel.w * hit).sum(1) / t.panel.w.sum(1)
        q = torch.quantile(boot, torch.tensor([0.025, 0.975], dtype=torch.float64, device=y.device)).tolist()
        acc.append([name, fmt(hit.mean().item(), q)])
        for k, v in enumerate(VARIETIES):
            tp = int(((pred == k) & (y == k)).sum())
            rec, prec = tp / max(int((y == k).sum()), 1), tp / max(int((pred == k).sum()), 1)
            per.append([name, v, f"{rec:.3f}", f"{prec:.3f}"])
            conf.append([name, v, *(str(int(((y == k) & (pred == j)).sum())) for j in range(len(VARIETIES)))])
    return (table(["model", "accuracy [95% CI]"], acc) + ["", *table(["model", "variety", "recall", "precision"], per)]
            + ["", "Confusion counts (rows = true variety, columns = predicted):", "",
               *table(["model", "true \\ predicted", *VARIETIES], conf)])


def folder_title(ms: list[Model]) -> str:
    """Title of a run folder's report."""
    m = ms[0]
    what = {"variety": "Variety CNN", "disease": "Disease CNN", "moo": "Six-head CNN (MOO)"}[m.kind]
    if m.kind == "disease":
        src = {"all": "all 998 leaves", "baco_chardonnay_vidal": "Baco + Chardonnay + Vidal"}.get(m.source, m.source)
        return f"{what}: {MR.LABEL[flat_config(m.folder)['backbone']]}, {src}, {MR.BANDS_NAME[m.bands]}"
    if m.kind == "moo":
        net, opt = m.name.split(", ")[:2]   # "six-head CNN", "AdamW"
        return f"{what}: {net.replace('six-head ', '')}, {opt}, {MR.BANDS_NAME[m.bands]}"
    return f"{what}: {m.name}, {MR.BANDS_NAME[m.bands]}"


INTRO = ("**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it "
         "picks the training epoch (validation). A model's score uses the mean probability of the seeds that "
         "finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely "
         "variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average "
         "precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals "
         "come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the "
         "same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md]({up}ALL_RUNS.md); "
         "every fixed method per task: [RESULTS.md]({up}RESULTS.md); each method tuned per fold: "
         "[RESULTS_TUNED.md]({up}RESULTS_TUNED.md); every other metric: `metrics.md` here.")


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
                + (seeds_text(m.seeds) if len(m.seeds) == 5 else f"in progress ({len(m.seeds)} of 5 folds so far)")
                for m in ms if m.seeds]
        lines = [f"# {folder_title(ms)}", "",
                 f"**Training.** {m0.setting if same else 'see each model below'} ({plan}). "
                 f"Folder `{folder.relative_to(ROOT)}`.", "",
                 "**What finished.**", "", *(f"- {w}" for w in what), "", INTRO.format(up=up), ""]
        mlines = [f"# {folder_title(ms)}: every metric", "",
                  "Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive "
                  "leaves called positive. Specificity: share of negative leaves called negative. Precision: share "
                  "of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is "
                  "called positive at P ≥ 0.5.", ""]
        tasks_here: dict = {}
        for m in ms:
            for t, s in scored.get(m.path, []):
                tasks_here.setdefault(t.title, (t, []))[1].append((m.name, s))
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


def mean_val(e: Scored) -> float:
    """Mean over the 5 folds of seed 0's lowest validation loss; inf when a fold diverged or has no seed-0 file.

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
    if e.val is None:
        return "not comparable"
    v = mean_val(e)
    return f"{v:.4f}" if np.isfinite(v) else "diverged"


def rank_rows(es: list[Scored], up: str = "", start: int = 0) -> list[list[str]]:
    """Ranking rows: place, linked model, seeds, mean validation loss, BA, AUPRC, AUC."""
    return [[str(start + i + 1), link(e, up), seeds_text(e.model.seeds), val_cell(e), fmt(e.score.ba, e.score.ba_ci),
             fmt(e.score.ap, e.score.ap_ci), fmt(e.score.auc, e.score.auc_ci)] for i, e in enumerate(es)]


RANK_HEAD = ["#", "model · bands · setting", "seeds", "mean val. loss", "bal. acc. [95% CI]", "AUPRC [95% CI]",
             "AUC [95% CI]"]


def method_key(e: Scored) -> tuple:
    """What makes a method: category, network, pooling, optimiser and aggregator (all in the name), bands and
    training leaves. The learning rate, weight decay and dropout are its settings, not part of it."""
    return (e.model.kind, e.model.name, e.model.bands, e.model.source)


def chosen_setting(es: list[Scored]) -> Scored | None:
    """One method's setting for every fold: the lowest mean validation loss over the 5 folds (seed 0).

    The professor's rule: a method (network + its settings) is the same on all folds. Ties go to the plan's
    setting, then to the label, never to a test score. A method with no comparable validation loss on this task
    (the six-head variety heads) keeps the plan's setting.
    """
    comp = [e for e in es if e.val is not None and np.isfinite(mean_val(e))]
    if comp:
        return min(comp, key=lambda e: (mean_val(e), not e.model.plan, e.model.label))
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


def fixed_entries(t: Task, kind: str | None = None) -> list[Scored]:
    """A task's methods (of one category, or all), each at its chosen setting, in display order."""
    groups: dict = {}
    for e in t.entries:
        if kind is None or e.model.kind == kind:
            groups.setdefault(method_key(e), []).append(e)
    chosen = (chosen_setting(es) for es in groups.values())
    return sorted((e for e in chosen if e is not None), key=method_order)


def fixed_table(t: Task, entries: list[Scored], up: str = "") -> list[str]:
    """One task: chance, the references, then every method at its chosen setting, with BA, AUPRC and AUC."""
    rows = [["*chance*", "", "", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}", "0.500"]]
    rows += [[f"*{r.name}*", "" if k[0] == MR.RULE else MR.BANDS_NAME[k[1]], "", "", "", *score_cells(r.score)]
             for k, r in t.refs.items()]
    rows += [[method_name(t, e, up), MR.BANDS_NAME[e.model.bands], e.model.setting, seeds_text(e.model.seeds),
              val_cell(e), *score_cells(e.score)] for e in entries]
    return table(["method", "bands", "chosen setting", "seeds", "mean val. loss", "bal. acc. [95% CI]",
                  "AUPRC [95% CI]", "AUC [95% CI]"], rows)


def spread_cell(entries: list[Scored]) -> str:
    """Median and range of balanced accuracy over a task's methods."""
    if not entries:
        return ""
    v = np.array([e.score.ba for e in entries])
    return f"{np.median(v):.3f} ({v.min():.3f}–{v.max():.3f})"


SET1_READ = (
    "**How to read it.** Every score is on field rows the model never trained on (5 folds, one row each): each "
    "fold trains on three rows, stops early on the next row (its validation row) and is scored on the held-out "
    "test row. **Each method keeps one setting on every fold.** A method is the network with its pooling, optimiser "
    "and (six-head) aggregator, its bands and training leaves; its setting (learning rate, weight decay, dropout) is "
    "the one, of the plan's and every tuning-grid setting it was trained with, whose seed-0 validation loss averaged "
    "over the 5 folds is lowest. The validation rows are other folds' test rows, which the professor accepted for "
    "this set. The six-head variety heads have no comparable loss and keep the plan's setting. Logistic regression "
    "picks its C on each fold's validation row, as fixed in the plan. No method is picked from the others. Scores pool the 5 test rows into "
    "one confusion matrix (AUC and AUPRC: one ranking), with the 5 seeds' probabilities averaged first. "
    "**Balanced accuracy (BA)**: the mean of the share of diseased leaves found and the share of healthy leaves "
    "found, calling a leaf diseased at P ≥ 0.5; chance 0.5 (variety: the mean share of each variety found, chance "
    "0.25). **AUPRC**: area under the precision-recall curve (average precision); chance is the share of diseased "
    "leaves. Brackets: 95% interval from 2000 resamples of leaves within each field row × class. The **variety-only "
    "rule** guesses a leaf's disease from its variety's disease rate alone; a pooled model must beat it to show it "
    "sees the disease rather than the variety. The **seeds** column matters: most tuning-grid settings of the "
    "six-head models trained seed 0 only. Each method tuned per fold on its own validation row is on "
    "[RESULTS_TUNED.md]({up}RESULTS_TUNED.md).")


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
        f"Built by `report_runs.py` from the saved predictions ({n_models} trained models in all; this page shows "
        "one setting per method). The planned comparisons, with their ✓/✗ marks, are on [COMPARISONS.md](COMPARISONS.md); "
        "set 2, each method tuned per fold, is on [RESULTS_TUNED.md](RESULTS_TUNED.md); every model ranked is on "
        "[ALL_RUNS.md](ALL_RUNS.md); each run folder has its own `final_report.md` and `metrics.md`.", "",
        SET1_READ.format(up=""), "",
        "## Score per task", "",
        "BA · AUPRC for the references; for the methods, the median balanced accuracy and its range (the highest of "
        "many methods is optimistic, since it is picked after seeing the test rows). Leafroll's planned rows leave out "
        "Cab Franc (1 leaf with leafroll in 250); the row \"Cab Franc included\" was added on request and only the "
        "six-head models scored those leaves.", "",
        *table(["task", "chance", "variety-only rule", "logistic regression (204 bands)",
                "logistic regression (RGB)", "methods", "BA: median (range)"], rows), "",
    ]
    for t in tasks:
        lines += [f"## {t.title}", "", *fixed_table(t, fixed_entries(t)), ""]
    return "\n".join(lines)


def anchor(title: str) -> str:
    """GitHub's heading anchor for a title."""
    a = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
    return a


def all_runs_markdown(tasks: list[Task], pending: list[Model]) -> str:
    """ALL_RUNS.md: every finished model of every task, ranked by mean validation loss, and what is unfinished."""
    lines = ["# Every model, ranked by validation loss", "",
             "Built by `report_runs.py`; see [RESULTS.md](RESULTS.md) for how to read the scores. Sorted by seed 0's "
             "validation loss, averaged over the 5 folds (lower is better; never the test rows); ties broken by "
             "balanced accuracy. Models whose loss is not comparable (the six-head variety heads) come last, sorted "
             "by test balanced accuracy. Each name links to its run folder's report.", ""]
    for t in tasks:
        ranked, other = by_validation(t)
        lines += [f"## {t.title}", "", f"Chance: BA {t.chance_ba:.3f}, AUPRC {t.chance_ap:.3f}.", "",
                  *table(RANK_HEAD, rank_rows(ranked) + rank_rows(other, start=len(ranked))), ""]
    lines += ["## Not finished", "", f"{len(pending)} models have started but have no prediction yet for some fold "
              "(the GPU queue is running them). Models the queue has not started are not listed; COMPARISONS.md "
              "lists the plan's.", "",
              *table(["model · bands · setting", "folder", "fold files so far"],
                     [[m.label, f"`{m.path.relative_to(ROOT)}`", str(sum(map(len, m.seeds.values())))]
                      for m in pending]), ""]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Per-category RESULTS.md and CONFIGURATIONS.md
# --------------------------------------------------------------------------
FAMILY_TITLE = {"variety": "Variety", "disease": "Disease", "moo": "MOO (six-head models)"}
SETTINGS_TEXT = [
    "**Training settings.** *Plan*: AdamW, learning rate 0.001, weight decay 0.01, dropout 0.5. *AdamW grid*: "
    "learning rate 0.0003 / 0.001 / 0.003 × weight decay 1e-4 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 "
    "combinations other than the plan's. *SGD grid* (six-head models only): momentum 0.9, learning rate 0.001 / "
    "0.003 / 0.01 / 0.03 / 0.1 × weight decay 5e-5 / 5e-4 / 5e-3 × dropout 0.25 / 0.5, 30 combinations.", "",
    "**Fixed for every CNN.** Whole leaf on a 212 × 212 canvas, pixels SNV-normalised (RGB: normalised r, g, b per "
    "pixel); batch 8; up to 80 epochs, early stopping with patience 15 on validation loss; augmentation; 5 folds, "
    "each holding out one field row, with the next row for validation. Plan models train 5 seeds; a grid setting "
    "trains seed 0, then seeds 1–4 on the folds where it had the lowest validation loss (tuning_grid/README.md).", ""]
LEAF_SET = {"all": "all 998", "baco_chardonnay_vidal": "Baco + Chardonnay + Vidal", "Baco": "Baco only",
            "Chardonnay": "Chardonnay only", "Vidal": "Vidal only"}   # config "variety" -> words


def coverage_cell(ms: list[Model], per_setting: int = 1) -> str:
    """How many settings of a cell finished, and how many are still training ("–" if none started)."""
    done = len({m.folder for m in ms if len(m.seeds) == 5}) if per_setting == 1 else sum(len(m.seeds) == 5 for m in ms)
    running = sum(0 < len(m.seeds) < 5 for m in ms)
    if not ms or (done == 0 and running == 0):
        return "–"
    return f"✓ {done}" + (f" (+{running} training)" if running else "")


def family_config_markdown(kind: str, models: list[Model]) -> str:
    """<category>/CONFIGURATIONS.md: which models were trained at which settings, built from the run folders."""
    ms = [m for m in models if m.kind == kind and m.seeds]
    title = f"# {FAMILY_TITLE[kind]}: configurations tested"
    intro = ("Built by `report_runs.py` from the run folders on disk, so it lists what was actually trained. A cell "
             "gives the number of finished settings (folders), or of models for the six-head grid (settings × methods); "
             "\"–\" means not trained.")
    lines = [title, "", intro, "", *SETTINGS_TEXT]
    if kind in ("variety", "disease"):
        names = list(dict.fromkeys(m.name for m in sorted(ms, key=lambda m: (not m.plan, m.name))))
        cols = [("plan", "all"), ("plan", "rgb"), ("grid", "all"), ("grid", "rgb")]
        head = ["model", "plan, 204 bands", "plan, RGB", "AdamW grid, 204 bands", "AdamW grid, RGB"]
        if kind == "variety":
            body = [[n, *(coverage_cell([m for m in ms if m.name == n and m.bands == b and m.plan == (g == "plan")])
                          for g, b in cols)] for n in names]
            lines += ["## CNNs", "", "One model per cell and setting, scored on the four varieties.", "",
                      *table(head, body), ""]
        else:
            sets = [s for s in LEAF_SET if any(m.source == s for m in ms)]
            lines += ["## CNNs", "", "Leafroll and red blotch are trained and scored separately. Each cell gives the "
                      "number of finished settings and the leaf sets (listed below) they were trained on.", ""]
            body = []
            for n in names:
                row = [n]
                for g, b in cols:
                    cells = {s: coverage_cell([m for m in ms if m.name == n and m.bands == b
                                               and m.plan == (g == "plan") and m.source == s]) for s in sets}
                    have = {s: c for s, c in cells.items() if c != "–"}
                    if not have:
                        row.append("–")
                    elif len(set(have.values())) == 1:   # the same count wherever trained
                        missing = [LEAF_SET[s] for s in sets if s not in have]
                        row.append(f"{next(iter(have.values()))} on all {len(sets)} leaf sets" if not missing else
                                   f"{next(iter(have.values()))} on {len(have)} leaf sets, not " + " or ".join(missing)
                                   if len(have) > len(missing) else
                                   f"{next(iter(have.values()))} on " + ", ".join(LEAF_SET[s] for s in have))
                    else:
                        row.append("; ".join(f"{LEAF_SET[s]} {c}" for s, c in have.items()))
                body.append(row)
            lines += [*table(head, body), "", "Leaf sets and tasks:", "",
                      *table(["leaf set", "leafroll", "red blotch"],
                             [[LEAF_SET[s], *("✓" if any(m.source == s and m.task == k for m in ms) else "–"
                                              for k in ("leafroll", "red_blotch"))] for s in sets]),
                      "", "Pooled leafroll trains on Baco + Chardonnay + Vidal only (Cab Franc has 1 leafroll leaf in "
                      "250), also inside the \"all 998\" folders.", ""]
        lr = sorted(p.name for p in (FAMILIES[kind] / "logistic_regression" / "results").iterdir() if p.is_dir())
        lines += ["## Logistic regression", "", "Per-pixel SNV, the leaf's mean spectrum (204 numbers, or 3 on RGB), "
                  "standardised, L2 logistic regression with balanced class weights; C from 1e-5 to 1e3 chosen by "
                  "validation log-loss.", "",
                  *table(["run folder", "bands"], [[f"`{n}`", "RGB" if n.endswith("rgb") else "204 bands"]
                                                   for n in lr]), ""]
    else:
        nets = list(dict.fromkeys(m.name.split(",")[0] for m in ms))
        cols = [("AdamW", True, "all"), ("AdamW", True, "rgb"), ("AdamW", False, "all"), ("SGD", False, "all")]
        head = ["network", "plan, 204 bands", "plan, RGB", "AdamW grid, 204 bands", "SGD grid, 204 bands"]
        body = []
        for n in nets:
            row = [n]
            for opt, plan, b in cols:
                sel = [m for m in ms if m.name.split(",")[0] == n and f", {opt}," in m.name and m.plan == plan
                       and m.bands == b]
                c = coverage_cell(sel, per_setting=0)
                row.append(c if c == "–" else f"{c} models ({len({m.folder for m in sel})} × {len({m.path.name for m in sel})} "
                                              "methods)")
            body.append(row)
        lines += ["## Six-head models", "", "Attention pooling. Each network is trained with each of the eight methods "
                  "(LS, MGDA, MGDA-GN, MGDA-LN, MGDA-LGN, SVD-PGA, OSNMF-PGA, UPGrad) at each setting, with AdamW and "
                  "with SGD. Each model keeps four checkpoints, the epoch with the lowest validation loss on the "
                  "variety heads, on red blotch, on leafroll, or on all six; each head is scored from its own.", "",
                  *table(head, body), ""]
    return "\n".join(lines)


def variety_tried_rows(ms: list[Model]) -> list[list[str]]:
    """One row per variety CNN and band set: how many settings were trained, and which."""
    rows = []
    for (name, bands) in dict.fromkeys((m.name, m.bands) for m in sorted(ms, key=lambda m: (m.bands != "all", m.name))):
        mine = [m for m in ms if m.name == name and m.bands == bands]
        grid = sum(not m.plan for m in mine)
        rows.append([name, MR.BANDS_NAME[bands],
                     f"plan + {grid} AdamW grid settings ({grid + 1})" if grid else "plan only (1)"])
    return rows


def variety_set2_rows(t: Task) -> list[list[str]]:
    """Set 2 on the variety task: each CNN with the full AdamW grid, each fold on its own validation row's choice.

    Read through tuning_grid/score_grid.py, so the numbers equal RESULTS_TUNED.md's. Imported here, not at the top,
    because score_grid imports this module.
    """
    import sys
    if str(ROOT / "tuning_grid") not in sys.path:
        sys.path.insert(0, str(ROOT / "tuning_grid"))
    import score_grid as SG
    rows = []
    for nw in MR.NETWORKS:
        tu = SG.variety_tuned(nw)
        if isinstance(tu, str):
            rows.append([MR.cnn_name(nw, "mean"), "204 bands", tu, "", "", ""])
            continue
        sc = MR.score_model(t.panel, tu.prob[:, t.panel.idx])
        picks = "; ".join(f"F{k + 1} {SG.short(SG.SETTINGS[c])}" for k, c in enumerate(tu.chosen))
        rows.append([MR.cnn_name(nw, "mean"), "204 bands", picks, *score_cells(sc)])
    return rows


def variety_results_markdown(t: Task, models: list[Model]) -> str:
    """variety_classification/RESULTS.md: what was tried, set 1 (one setting per method, ranked by validation
    loss, 204 bands and RGB), set 2 (the grid tuned per fold), then every model at every setting."""
    ms = [m for m in models if m.kind == "variety" and len(m.seeds) == 5]
    es = [e for e in t.entries if e.model.kind == "variety"]
    refs = {k: r for k, r in t.refs.items()}
    head = ["model", "bands", "setting", "seeds", "mean val. loss", "bal. acc. [95% CI]", "AUPRC [95% CI]",
            "AUC [95% CI]"]
    chance = ["*chance*", "", "", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}", "0.500"]

    def ref_row(bands: str, width: int) -> list[str]:
        r = refs[(MR.BASELINE, bands)]
        return [f"*{r.name}*", MR.BANDS_NAME[bands], *[""] * (width - 5), *score_cells(r.score)]

    def row(e: Scored) -> list[str]:
        return [f"[{e.name}](../{e.model.report})", MR.BANDS_NAME[e.model.bands], e.model.setting,
                seeds_text(e.model.seeds), val_cell(e), *score_cells(e.score)]

    lines = [
        "# Variety: results", "",
        "Built by `report_runs.py` (repo root) from every finished variety CNN, with logistic regression for "
        "reference. The task: tell the four varieties (Baco, Cab Franc, Chardonnay, Vidal) apart, 998 leaves. Every "
        "score is on field rows the model never trained on: 5 folds, each training on three rows, stopping early on "
        "the next row (the validation row) and scored on the held-out row. **Balanced accuracy (BA)**: the mean share "
        "of each variety found (chance 0.25). **AUPRC** and **AUC**: one-vs-rest, averaged over the varieties. "
        "Brackets: 95% interval from 2000 resamples of leaves within each field row × variety. The five seeds' "
        "probabilities are averaged before scoring. **Mean val. loss**: seed 0's lowest validation loss, averaged over "
        "the 5 folds. All categories: [../RESULTS.md](../RESULTS.md) (set 1), "
        "[../RESULTS_TUNED.md](../RESULTS_TUNED.md) (set 2); what was trained, cell by cell: "
        "[CONFIGURATIONS.md](CONFIGURATIONS.md).", "",
        "## What was tried", "",
        "- **Networks:** the small CNN and the small ResNet (`helpers/backbones.py`), each plain, with ECA "
        "(channel attention) or with CBAM (channel + spatial attention); 6 backbones.",
        "- **Pooling over the leaf:** mean pooling or attention pooling; 6 backbones × 2 = 12 CNNs.",
        "- **Bands:** all 204 bands (each pixel SNV-normalised) or RGB (the bands nearest 640, 550 and 460 nm, each "
        "pixel's r, g, b normalised).",
        "- **Plan setting** (every CNN, both band sets): AdamW, learning rate 0.001, weight decay 0.01, dropout 0.5.",
        "- **AdamW grid** (CNN and small ResNet with mean pooling, 204 bands; `tuning_grid/`): learning rate 0.0003 / "
        "0.001 / 0.003 × weight decay 0.0001 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 settings other than the plan's.",
        "- **The same for every CNN:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 "
        "epochs, stopping early on the validation row's loss (patience 15); cross-entropy; 5 seeds (0–4).",
        "- **Logistic regression:** the leaf's mean spectrum (204 numbers, or 3 on RGB), standardised, L2 with "
        "balanced class weights; C from 1e-5 to 1e3, chosen on each fold's validation row.",
        "- **Six-head models** also have variety heads; their loss is not comparable, so they are on "
        "[../moo_single_task_learning/RESULTS.md](../moo_single_task_learning/RESULTS.md), not here.", "",
        *table(["CNN", "bands", "settings trained"], variety_tried_rows(ms)), "",
        "## Set 1: one setting per method, the same on every fold", "",
        "Each method (network, pooling, bands) keeps one learning rate, weight decay and dropout on all 5 folds: of the "
        "settings it was trained with, the one with the lowest mean validation loss. Methods trained at the plan's "
        "setting only keep it. Ranked by mean validation loss, so the first row is the top method by validation loss.",
        ""]
    set1 = fixed_entries(t, "variety")
    for bands in ("all", "rgb"):
        ranked = sorted((e for e in set1 if e.model.bands == bands), key=lambda e: (mean_val(e), e.model.label))
        lines += [f"### {MR.BANDS_NAME[bands]}", "",
                  *table(["#", *head], [["", *chance], ["", *ref_row(bands, len(head))]]
                         + [[str(i + 1), *row(e)] for i, e in enumerate(ranked)]), ""]
    lines += [
        "## Set 2: the grid, tuned per fold", "",
        "Only the methods trained at every grid setting (CNN and small ResNet, mean pooling, 204 bands). Each fold "
        "takes the setting (learning rate / weight decay / dropout) with the lowest validation loss, the mean over the "
        "5 seeds, on its own validation row, so folds can differ; the same numbers as "
        "[../RESULTS_TUNED.md](../RESULTS_TUNED.md).", "",
        *table(["model", "bands", "setting chosen per fold (F = fold)", "bal. acc. [95% CI]", "AUPRC [95% CI]",
                "AUC [95% CI]"],
               [["*chance*", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}", "0.500"],
                ref_row("all", 6)] + variety_set2_rows(t)), "",
        "## All results", "",
        f"Every finished variety CNN at every setting ({len(es)} models): 204 bands first, then RGB; within each, by "
        "model, then by mean validation loss.", "",
        *table(head, [chance, ref_row("all", len(head)), ref_row("rgb", len(head))]
               + [row(e) for e in sorted(es, key=lambda e: (e.model.bands != "all", e.name, mean_val(e)))]), ""]
    return "\n".join(lines)


def disease_set2(t: Task, meta998, cache: dict) -> list[list[str]]:
    """Set 2 on one disease task: CNN and small ResNet (mean pooling, 204 bands) tuned per fold on the AdamW grid.

    Read through tuning_grid/score_grid.py, so the numbers equal RESULTS_TUNED.md's (CNN + CBAM's grid is left
    out there and here: it was added after its test score was seen). Empty for tasks set 2 does not score.
    """
    import sys
    if str(ROOT / "tuning_grid") not in sys.path:
        sys.path.insert(0, str(ROOT / "tuning_grid"))
    import score_grid as SG
    s = t.setting
    if not any(s is x for x in MR.SETTINGS):
        return []
    rows = []
    for nw in MR.NETWORKS:
        key = (s.source, s.task, nw)
        if key not in cache:   # red blotch on all 998 is scored twice (with and without Cab Franc)
            cache[key] = SG.disease_tuned(s.source, s.task, nw, MR.positions(meta998, MR.disease_lr.load_meta(s.source)))
        tu = cache[key]
        if isinstance(tu, str):
            rows.append([t.title, MR.cnn_name(nw, "mean"), tu, "", "", ""])
            continue
        sc = MR.score_model(t.panel, tu.prob[:, t.panel.idx])
        picks = "; ".join(f"F{k + 1} {SG.short(SG.SETTINGS[c])}" for k, c in enumerate(tu.chosen))
        rows.append([t.title, MR.cnn_name(nw, "mean"), picks, *score_cells(sc)])
    return rows


def disease_tried_rows(ms: list[Model]) -> list[list[str]]:
    """One row per disease CNN and band set: the leaf sets it trained on, and its settings on each."""
    rows = []
    for (name, bands) in dict.fromkeys((m.name, m.bands) for m in sorted(ms, key=lambda m: (m.bands != "all", m.name))):
        mine = [m for m in ms if m.name == name and m.bands == bands]
        sets = [s for s in LEAF_SET if any(m.source == s for m in mine)]
        grid = {s: len({m.folder for m in mine if m.source == s and not m.plan}) for s in sets}
        tuned = [s for s in sets if grid[s]]
        rows.append([name, MR.BANDS_NAME[bands], ", ".join(LEAF_SET[s] for s in sets),
                     "plan only (1)" if not tuned else
                     f"plan + {max(grid.values())} AdamW grid settings ({max(grid.values()) + 1})"
                     + ("" if len(tuned) == len(sets) else " on " + ", ".join(LEAF_SET[s] for s in tuned)
                        + "; plan only on the rest")])
    return rows


def disease_results_markdown(tasks: list[Task], models: list[Model], meta998) -> str:
    """disease_classification/RESULTS.md: what was tried, a summary, set 1 per task (one setting per method,
    ranked by validation loss within each band set), set 2 (the grid tuned per fold), then every model."""
    ms = [m for m in models if m.kind == "disease" and len(m.seeds) == 5]
    ts = [t for t in tasks if t.setting is not None and any(e.model.kind == "disease" for e in t.entries)]
    head = ["#", "method", "bands", "setting", "seeds", "mean val. loss", "bal. acc. [95% CI]", "AUPRC [95% CI]",
            "AUC [95% CI]"]

    def refs(t: Task) -> list[list[str]]:
        out = [["", "*chance*", "", "", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}", "0.500"]]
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

    cache: dict = {}
    set2 = {t.title: disease_set2(t, meta998, cache) for t in ts}
    summary = []
    for t in ts:
        s1 = [e for e in fixed_entries(t, "disease")]
        two = {r[1]: (f"{float(r[3].split()[0]):.3f} · {float(r[4].split()[0]):.3f}" if r[3] else r[2])
               for r in set2[t.title]}
        summary.append([t.title, f"{t.chance_ba:.3f} · {t.chance_ap:.3f}", ref_cell(t, (MR.RULE, "all")),
                        ref_cell(t, (MR.BASELINE, "all")),
                        top_cell(t, [e for e in s1 if e.model.bands == "all"]),
                        top_cell(t, [e for e in s1 if e.model.bands == "rgb"]),
                        two.get(MR.cnn_name("small_cnn", "mean"), "–"),
                        two.get(MR.cnn_name("small_resnet", "mean"), "–")])
    lines = [
        "# Disease: results", "",
        "Built by `report_runs.py` (repo root) from every finished single-task disease CNN, with logistic regression "
        "and the variety-only rule for reference; the six-head models are on "
        "[../moo_single_task_learning/RESULTS.md](../moo_single_task_learning/RESULTS.md). Leafroll and red blotch are "
        "always trained and scored separately. Every score is on field rows the model never trained on: 5 folds, "
        "each training on three rows, stopping early on the next row (the validation row) and scored on the held-out "
        "row. **Balanced accuracy (BA)**: the mean of the share of diseased leaves found and the share of healthy "
        "leaves found, at P ≥ 0.5 (chance 0.5). **AUPRC**: area under the precision-recall curve (chance = the share "
        "of diseased leaves). Brackets: 95% interval from 2000 resamples of leaves within each field row × class. The "
        "five seeds' probabilities are averaged before scoring. **Mean val. loss**: seed 0's lowest validation loss, "
        "averaged over the 5 folds. The **variety-only rule** guesses a leaf's disease from its variety's disease "
        "rate alone; a pooled model must beat it to show it sees the disease rather than the variety. All "
        "categories: [../RESULTS.md](../RESULTS.md) (set 1), [../RESULTS_TUNED.md](../RESULTS_TUNED.md) (set 2); "
        "what was trained, cell by cell: [CONFIGURATIONS.md](CONFIGURATIONS.md).", "",
        "## What was tried", "",
        "- **Networks:** the small CNN and the small ResNet (`helpers/backbones.py`), each plain, with ECA "
        "(channel attention) or with CBAM (channel + spatial attention); 6 backbones.",
        "- **Pooling over the leaf:** mean pooling or attention pooling; 6 backbones × 2 = 12 CNNs.",
        "- **Bands:** all 204 bands (each pixel SNV-normalised) or RGB (the bands nearest 640, 550 and 460 nm, each "
        "pixel's r, g, b normalised).",
        "- **Leaves trained on:** one variety at a time (Baco, Chardonnay, Vidal; Cab Franc has too few positives), "
        "all 998 leaves, or Baco + Chardonnay + Vidal (red blotch without Cab Franc). Pooled leafroll always leaves "
        "Cab Franc out (1 leafroll leaf in 250).",
        "- **Plan setting** (every CNN, every leaf set; RGB on most): AdamW, learning rate 0.001, weight decay 0.01, "
        "dropout 0.5.",
        "- **AdamW grid** (`tuning_grid/`, 204 bands): learning rate 0.0003 / 0.001 / 0.003 × weight decay 0.0001 / "
        "0.01 / 0.1 × dropout 0.25 / 0.5, the 17 settings other than the plan's. CNN and small ResNet with mean "
        "pooling on every leaf set; CNN + CBAM with mean pooling on red blotch, all 998 leaves (added after its test "
        "score was seen, so not in set 2).",
        "- **The same for every CNN:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 "
        "epochs, stopping early on the validation row's loss (patience 15); class-weighted cross-entropy; 5 seeds.",
        "- **Logistic regression:** the leaf's mean spectrum (204 numbers, or 3 on RGB), standardised, L2 with "
        "balanced class weights; C from 1e-5 to 1e3, chosen on each fold's validation row.", "",
        *table(["CNN", "bands", "leaves trained on", "settings trained"], disease_tried_rows(ms)), "",
        f"{len(ms)} finished disease CNNs (a model = one network, bands, setting, leaf set and disease).", "",
        "## Summary", "",
        "BA · AUPRC. *Set 1, top*: of the methods at their one setting (below), the one with the lowest mean "
        "validation loss. *Set 2*: the grid tuned per fold.", "",
        *table(["task", "chance", "variety-only rule", "logistic regression (204 bands)", "set 1, top (204 bands)",
                "set 1, top (RGB)", "set 2, CNN, mean pool", "set 2, small ResNet, mean pool"], summary), "",
        "## Set 1: one setting per method, the same on every fold", "",
        "Each method (network, pooling, bands, leaves trained on) keeps one learning rate, weight decay and dropout "
        "on all 5 folds: of the settings it was trained with, the one with the lowest mean validation loss. Methods "
        "trained at the plan's setting only keep it. Within each band set, ranked by mean validation loss (# = rank).",
        ""]
    for t in ts:
        es = fixed_entries(t, "disease")
        body = refs(t)
        for bands in ("all", "rgb"):
            body += [row(t, e, str(i + 1)) for i, e in enumerate(ranked([e for e in es if e.model.bands == bands]))]
        lines += [f"### {t.title}", "", *table(head, body), ""]
    lines += [
        "## Set 2: the grid, tuned per fold", "",
        "Only the methods trained at every grid setting (CNN and small ResNet, mean pooling, 204 bands). Each fold "
        "takes the setting (learning rate / weight decay / dropout) with the lowest validation loss, the mean over the "
        "5 seeds, on its own validation row, so folds can differ; the same numbers as "
        "[../RESULTS_TUNED.md](../RESULTS_TUNED.md).", "",
        *table(["task", "method", "setting chosen per fold (F = fold)", "bal. acc. [95% CI]", "AUPRC [95% CI]",
                "AUC [95% CI]"], [r for t in ts for r in set2[t.title]]), "",
        "## All results", "",
        "Every finished disease CNN at every setting, per task: 204 bands first, then RGB; within each, by method, "
        "then by mean validation loss.", ""]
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
        plan = len({m.folder for m in mine if m.plan})
        grid = len({m.folder for m in mine if not m.plan})
        what = (("plan" if opt == "AdamW" else "plan SGD rate") if plan else "") + (
            f"{' + ' if plan else ''}{grid} grid settings" if grid else "")
        five = sum(sorted(map(len, m.seeds.values())) == [5] * 5 for m in mine)
        rows.append([net, opt, MR.BANDS_NAME[bands], f"{what} ({plan + grid})", str(len({m.path.name for m in mine})),
                     f"{len(mine)} models; {five} with 5 seeds on every fold"])
    return rows


def moo_set2(t: Task, meta998) -> list[list[str]]:
    """Set 2 on one task: each six-head method (204 bands) tuned per fold, as on RESULTS_TUNED.md.

    Each test fold takes the setting with the lowest seed-0 validation loss on its own validation row, recorded by
    tuning_grid/moo_stage2.py; read through score_grid.moo_tuned, so the numbers equal RESULTS_TUNED.md's.
    """
    import sys
    if str(ROOT / "tuning_grid") not in sys.path:
        sys.path.insert(0, str(ROOT / "tuning_grid"))
    import score_grid as SG
    heads_on = [(ck, st) for ck, _title, st in MR.MOO_TASKS] + [("leafroll", LEAFROLL_ALL)]
    cks = [ck for ck, st in heads_on if (st is None and t.setting is None) or (st is not None and st is t.setting)]
    if not cks:
        return []
    ck = cks[0]
    paths = meta998.path.to_numpy()
    rows = []
    for opt in MR.OPTIMIZERS:
        settings = SG.SETTINGS if opt == "adamw" else SG.SGD_SETTINGS
        for nw in MR.NETWORKS:
            for method in MR.METHODS:
                name = MR.moo_name(nw, opt, method)
                P = SG.moo_tuned(nw, opt, method, ck, paths)
                if isinstance(P, str):
                    rows.append([name, P, "", "", ""])
                    continue
                heads = MR.MOO_CHECKPOINTS[ck]
                P = P[:, :, heads]
                P = P[:, :, 0] if len(heads) == 1 else P
                rec = json.loads((SG.HERE / "results" / f"moo_{opt}_{nw}_{method}.json").read_text())
                j = rec["checkpoints"].index(ck)
                picks = "; ".join(f"F{k + 1} {SG.short(settings[rec['chosen_index'][k][j]])}" for k in MR.FOLDS)
                rows.append([name, picks, *score_cells(MR.score_model(t.panel, P[:, t.panel.idx]))])
    return rows


def moo_results_markdown(tasks: list[Task], models: list[Model], meta998) -> str:
    """moo_single_task_learning/RESULTS.md: what was tried, a summary, set 1 per task (one setting per method,
    ranked by validation loss within each band set), set 2 (each method tuned per fold), then every model."""
    ms = [m for m in models if m.kind == "moo" and len(m.seeds) == 5]
    ts = [t for t in tasks if any(e.model.kind == "moo" for e in t.entries)]
    head = ["#", "method", "bands", "setting", "seeds", "mean val. loss", "bal. acc. [95% CI]", "AUPRC [95% CI]",
            "AUC [95% CI]"]

    def refs(t: Task) -> list[list[str]]:
        out = [["", "*chance*", "", "", "", "", f"{t.chance_ba:.3f}", f"{t.chance_ap:.3f}", "0.500"]]
        return out + [["", f"*{r.name}*", "" if k[0] == MR.RULE else MR.BANDS_NAME[k[1]], "", "", "",
                       *score_cells(r.score)] for k, r in t.refs.items()]

    def row(t: Task, e: Scored, rank: str = "") -> list[str]:
        return [rank, method_name(t, e, "../"), MR.BANDS_NAME[e.model.bands], e.model.setting,
                seeds_text(e.model.seeds), val_cell(e), *score_cells(e.score)]

    def ranked(es: list[Scored]) -> list[Scored]:
        return sorted(es, key=lambda e: (mean_val(e) if e.val is not None else np.inf, e.model.label))

    def top_cell(es: list[Scored]) -> str:
        if not es:
            return "–"
        e = ranked(es)[0]
        if e.val is None:   # the six-head variety heads: no comparable loss to rank on
            return "not ranked (no comparable validation loss)"
        return f"{e.name}: {e.score.ba:.3f} · {e.score.ap:.3f}"

    set2 = {t.title: moo_set2(t, meta998) for t in ts}
    summary = []
    for t in ts:
        s1 = fixed_entries(t, "moo")
        ba2 = [float(r[2].split()[0]) for r in set2[t.title] if r[2]]
        summary.append([t.title, f"{t.chance_ba:.3f} · {t.chance_ap:.3f}", ref_cell(t, (MR.RULE, "all")),
                        ref_cell(t, (MR.BASELINE, "all")),
                        top_cell([e for e in s1 if e.model.bands == "all"]),
                        top_cell([e for e in s1 if e.model.bands == "rgb"]),
                        f"{np.median(ba2):.3f} ({min(ba2):.3f}–{max(ba2):.3f}), {len(ba2)} of {len(set2[t.title])} "
                        "ready" if ba2 else "–"])
    lines = [
        "# MOO (six-head models): results", "",
        "Built by `report_runs.py` (repo root) from every finished six-head model, with logistic regression and the "
        "variety-only rule for reference; the single-task CNNs are on "
        "[../variety_classification/RESULTS.md](../variety_classification/RESULTS.md) and "
        "[../disease_classification/RESULTS.md](../disease_classification/RESULTS.md). Every score is on field rows "
        "the model never trained on: 5 folds, each training on three rows, stopping early on the next row (the "
        "validation row) and scored on the held-out row. **Balanced accuracy (BA)**: the mean share of each class "
        "found, at P ≥ 0.5 for a disease (chance 0.5; variety 0.25). **AUPRC**: area under the precision-recall "
        "curve (disease: chance = the share of diseased leaves; variety: one-vs-rest, averaged). Brackets: 95% "
        "interval from 2000 resamples of leaves within each field row × class. The five seeds' probabilities are "
        "averaged before scoring. **Mean val. loss**: seed 0's lowest validation loss on that head, averaged over the "
        "5 folds (the variety heads' loss is not comparable with the variety CNNs', so variety is not ranked). The "
        "**variety-only rule** guesses a leaf's disease from its variety's disease rate alone; a pooled model must "
        "beat it to show it sees the disease rather than the variety. All categories: [../RESULTS.md](../RESULTS.md) "
        "(set 1), [../RESULTS_TUNED.md](../RESULTS_TUNED.md) (set 2); what was trained, cell by cell: "
        "[CONFIGURATIONS.md](CONFIGURATIONS.md).", "",
        "## What was tried", "",
        "- **One network, six outputs:** four variety heads, red blotch and leafroll, on a shared backbone; all 998 "
        "leaves (leafroll masks Cab Franc, which has 1 leafroll leaf in 250).",
        "- **Networks:** the small CNN and the small ResNet, attention pooling.",
        "- **Methods (how the six gradients are combined):** LS (plain sum), MGDA, MGDA-GN, MGDA-LN, MGDA-LGN, "
        "SVD-PGA, OSNMF-PGA, UPGrad.",
        "- **Bands:** all 204 bands; RGB at the plan's AdamW setting only (listed in the table once finished).",
        "- **AdamW:** the plan's setting (learning rate 0.001, weight decay 0.01, dropout 0.5) and the grid's other "
        "17: learning rate 0.0003 / 0.001 / 0.003 × weight decay 0.0001 / 0.01 / 0.1 × dropout 0.25 / 0.5.",
        "- **SGD** (momentum 0.9), the grid: learning rate 0.001 / 0.003 / 0.01 / 0.03 / 0.1 × weight decay 5e-5 / "
        "5e-4 / 5e-3 × dropout 0.25 / 0.5, 30 settings; it includes the plan's five SGD rates (weight decay 5e-4, "
        "dropout 0.5).",
        "- **Seeds:** the plan's runs train 5 seeds; a grid setting trains seed 0, then seeds 1–4 only on the folds "
        "where it was chosen (`tuning_grid/moo_stage2.py`).",
        "- **Checkpoints:** each model keeps the epoch with the lowest validation loss on the variety heads, on red "
        "blotch, on leafroll and on all six; each head is scored from its own.",
        "- **The same for every model:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 "
        "epochs, early stopping with patience 15; class-weighted cross-entropy per head.", "",
        *table(["network", "optimiser", "bands", "settings trained", "methods", "models"], moo_tried_rows(ms)), "",
        "## Summary", "",
        "BA · AUPRC. *Set 1, top*: of the methods at their one setting (below), the one with the lowest mean "
        "validation loss. *Set 2*: the methods tuned per fold, median BA (range).", "",
        *table(["task", "chance", "variety-only rule", "logistic regression (204 bands)", "set 1, top (204 bands)",
                "set 1, top (RGB)", "set 2, BA median (range)"], summary), "",
        "## Set 1: one setting per method, the same on every fold", "",
        "Each method (network, optimiser, method, bands) keeps one learning rate, weight decay and dropout on all 5 "
        "folds: of the settings it was trained with, the one with the lowest mean validation loss. Variety keeps the "
        "plan's setting. Within each band set, ranked by mean validation loss (# = rank). **Seeds**: many grid "
        "settings have seed 0 only.", ""]
    for t in ts:
        es = fixed_entries(t, "moo")
        body = refs(t)
        for bands in ("all", "rgb"):
            body += [row(t, e, str(i + 1)) for i, e in enumerate(ranked([e for e in es if e.model.bands == bands]))]
        lines += [f"### {t.title}", "", *table(head, body), ""]
    lines += [
        "## Set 2: each method tuned per fold", "",
        "Every method with the full grid (204 bands). Each fold takes the setting (learning rate / weight decay / "
        "dropout) with the lowest seed-0 validation loss on its own validation row, then trains seeds 1–4 there; "
        "folds can differ. The same numbers as [../RESULTS_TUNED.md](../RESULTS_TUNED.md).", ""]
    for t in ts:
        if set2[t.title]:
            lines += [f"### {t.title}", "",
                      *table(["method", "setting chosen per fold (F = fold)", "bal. acc. [95% CI]", "AUPRC [95% CI]",
                              "AUC [95% CI]"], set2[t.title]), ""]
    lines += ["## All results", "",
              "Every finished six-head model at every setting, per task: 204 bands first, then RGB; within each, by "
              "method, then by mean validation loss.", ""]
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
    finished = [m for m in models if len(m.seeds) == 5]
    OUT.write_text(results_markdown(tasks, len(finished)))
    ALL_OUT.write_text(all_runs_markdown(tasks, [m for m in models if m.seeds and len(m.seeds) < 5]))
    for kind, folder in FAMILIES.items():
        page = (variety_results_markdown(next(t for t in tasks if t.setting is None), models) if kind == "variety"
                else disease_results_markdown(tasks, models, meta998) if kind == "disease"
                else moo_results_markdown(tasks, models, meta998))
        (folder / "RESULTS.md").write_text(page)
        (folder / "CONFIGURATIONS.md").write_text(family_config_markdown(kind, models))
    log.info("[saved] RESULTS.md, ALL_RUNS.md, 3 category RESULTS.md + CONFIGURATIONS.md and %d run folders' reports "
             "(%d finished models)", n_folders, len(finished))


if __name__ == "__main__":
    main()
