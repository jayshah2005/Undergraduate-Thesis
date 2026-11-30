"""MOO grid, stage 2: pick each test row's setting on its validation row (seed 0) and queue seeds 1-4 of the winners."""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "moo_single_task_learning"))
from grid import PLAN, SETTINGS, SGD_SETTINGS, flags, label, sgd_flags  # noqa: E402
import run_moo  # noqa: E402

OUT = HERE / "results"
FOLDS = range(5)
MOO_DIR = ROOT / "moo_single_task_learning"
# With a second GPU machine, a step's inputs can still be running or copying back when the step comes up.
# It is then put back after the next job, at most this many times; after that a missing run fails the step.
MAX_DEFER = 240
# Per optimizer: the settings tried, the one already run with 5 seeds (the plan's; none for SGD), the flags of a
# setting and its results-folder suffix.
GRIDS = {
    "adamw": (SETTINGS, PLAN, flags, lambda s: run_moo.grid_suffix(*s)),
    "sgd": (SGD_SETTINGS, None, sgd_flags, lambda s: run_moo.sgd_grid_suffix(*s)),
}


def seed0_losses(network: str, method: str, optimizer: str, bands: str = "all") -> np.ndarray:
    """Best validation loss of seed 0, per setting, test fold and checkpoint choice.

    A run that diverged has NaN, which counts as the worst loss. A missing run stops the stage:
    choosing without it would silently shrink the grid.

    :param network: A value of run_moo.NETWORKS.
    :type network: str
    :param method: A value of run_moo.METHODS.
    :type method: str
    :param optimizer: "adamw" or "sgd".
    :type optimizer: str
    :param bands: "all" (the grids run on 204 bands).
    :type bands: str
    :return: Losses, shape (settings, 5, len(run_moo.CHECKPOINTS)).
    :rtype: np.ndarray
    :raises FileNotFoundError: if a seed-0 run is missing.
    """
    settings, _plan, _flags, suffix = GRIDS[optimizer]
    out = np.full((len(settings), len(FOLDS), len(run_moo.CHECKPOINTS)), np.nan)
    for i, s in enumerate(settings):
        folder = run_moo.results_dir(network, optimizer, bands, suffix=suffix(s)) / method / "seed0"
        for k in FOLDS:
            f = np.load(folder / f"fold{k}.npz")
            out[i, k] = [float(f[f"val_loss_{c}"]) for c in run_moo.CHECKPOINTS]
    return out


def choose(losses: np.ndarray) -> np.ndarray:
    """Index of the setting with the lowest validation loss, per test fold and checkpoint choice.

    Each test fold chooses on its own validation row only: averaging over folds would let a row's
    test leaves (the validation row of another fold) help choose the setting it is scored with.

    :param losses: From :func:`seed0_losses`, shape (settings, folds, checkpoints).
    :type losses: np.ndarray
    :return: Setting index, shape (folds, checkpoints).
    :rtype: np.ndarray
    """
    return np.where(np.isfinite(losses), losses, np.inf).argmin(0)


def run_jobs(network: str, method: str, optimizer: str, chosen: np.ndarray, seeds: str, bands: str = "all",
             skip_plan: bool = True) -> list[str]:
    """Queue lines training the given seeds of every chosen setting, on the folds that chose it.

    :param network: A value of run_moo.NETWORKS.
    :type network: str
    :param method: A value of run_moo.METHODS.
    :type method: str
    :param optimizer: "adamw" or "sgd".
    :type optimizer: str
    :param chosen: From :func:`choose`, shape (folds, checkpoints).
    :type chosen: np.ndarray
    :param seeds: The seeds, e.g. "1 2 3 4".
    :type seeds: str
    :param bands: "all" or "rgb".
    :type bands: str
    :param skip_plan: Leave out the plan's AdamW setting, which already has all 5 seeds on 204 bands.
    :type skip_plan: bool
    :return: One shell command per chosen setting, in grid order.
    :rtype: list[str]
    """
    settings, plan, setting_flags, _suffix = GRIDS[optimizer]
    jobs = []
    for i, s in enumerate(settings):
        folds = [k for k in FOLDS if (chosen[k] == i).any()]
        if not folds or (skip_plan and s == plan):
            continue
        jobs.append(f"cd {MOO_DIR} && PYTHONPATH=../../torchjd/src ../.venv/bin/python -u run_moo.py "
                    f"--network {network} --optimizer {optimizer} --method {method} --bands {bands} "
                    f"{setting_flags(s)} --seeds {seeds} --folds {' '.join(map(str, folds))}")
    return jobs


def put_first(pending: Path, jobs: list[str]) -> None:
    """Insert jobs at the front of the queue's pending list, under the lock the queue runner takes.

    :param pending: The queue's pending.txt (its lock is pending.lock beside it).
    :type pending: Path
    :param jobs: Shell commands, run in this order.
    :type jobs: list[str]
    """
    with open(pending.with_name("pending.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        rest = pending.read_text() if pending.exists() else ""
        tmp = pending.with_suffix(".stage2.tmp")
        tmp.write_text("".join(j + "\n" for j in jobs) + rest)
        os.replace(tmp, pending)


def put_after_next(pending: Path, job: str) -> None:
    """Put a job second in the queue's pending list (after the next job), under the queue runner's lock.

    :param pending: The queue's pending.txt.
    :type pending: Path
    :param job: One shell command.
    :type job: str
    """
    with open(pending.with_name("pending.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        lines = pending.read_text().splitlines(keepends=True) if pending.exists() else []
        tmp = pending.with_suffix(".defer.tmp")
        tmp.write_text("".join(lines[:1]) + job + "\n" + "".join(lines[1:]))
        os.replace(tmp, pending)


def defer(pending: Path, job: str, missing: str) -> str:
    """Wait 30 s, then put a step whose inputs are not all here yet back in the queue, after the next job.

    :param pending: The queue's pending.txt.
    :type pending: Path
    :param job: The step's queue line, with its --defer count already raised.
    :type job: str
    :param missing: The first input not found, for the log line.
    :type missing: str
    :return: The log line.
    :rtype: str
    """
    time.sleep(30)   # so a queue holding only this step does not spin through MAX_DEFER at once
    put_after_next(pending, job)
    return f"waiting for {missing}; put back after the next job"


def portable(jobs: list[str]) -> list[str]:
    """Queue lines with paths relative to the repo, for the records that go to GitHub (no home folder in them).

    :param jobs: Shell commands from :func:`run_jobs`.
    :type jobs: list[str]
    :return: The same commands, ROOT stripped.
    :rtype: list[str]
    """
    return [j.replace(f"{ROOT}/", "") for j in jobs]


def record(network: str, method: str, optimizer: str, losses: np.ndarray, chosen: np.ndarray,
           jobs: list[str]) -> dict:
    """What stage 2 chose and queued, for results/moo_<optimizer>_<network>_<method>.json.

    :return: The record (settings as labels; losses per setting, fold and checkpoint choice).
    :rtype: dict
    """
    settings = GRIDS[optimizer][0]
    return {"network": network, "method": method, "optimizer": optimizer, "bands": "all",
            "rule": "per test fold and checkpoint choice, the lowest seed-0 validation loss on that fold's "
                    "validation row",
            "checkpoints": list(run_moo.CHECKPOINTS),
            "settings": [label(s) for s in settings],
            "chosen": {c: [label(settings[chosen[k, j]]) for k in FOLDS] for j, c in enumerate(run_moo.CHECKPOINTS)},
            "chosen_index": chosen.tolist(),
            "seed0_val_loss": {label(s): losses[i].tolist() for i, s in enumerate(settings)},
            "queued": portable(jobs)}


def main() -> None:
    """Choose, record the choices, then queue the winners' remaining seeds."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--network", choices=run_moo.NETWORKS, required=True)
    ap.add_argument("--method", choices=run_moo.METHODS, required=True)
    ap.add_argument("--optimizer", choices=tuple(GRIDS), default="adamw")
    ap.add_argument("--pending", type=Path, required=True, help="the GPU queue's pending.txt")
    ap.add_argument("--defer", type=int, default=0, help="how often this step was already put back in the queue")
    args = ap.parse_args()

    try:
        losses = seed0_losses(args.network, args.method, args.optimizer)
    except FileNotFoundError as e:
        if args.defer >= MAX_DEFER:
            raise
        again = (f"cd {ROOT} && .venv/bin/python -u tuning_grid/moo_stage2.py --network {args.network} "
                 f"--method {args.method} --optimizer {args.optimizer} --pending {args.pending} "
                 f"--defer {args.defer + 1}")
        print(f"[stage 2] {args.optimizer} {args.network} {args.method}: {defer(args.pending, again, e.filename)}",
              flush=True)
        return
    chosen = choose(losses)
    jobs = run_jobs(args.network, args.method, args.optimizer, chosen, "1 2 3 4")

    OUT.mkdir(exist_ok=True)
    rec = record(args.network, args.method, args.optimizer, losses, chosen, jobs)
    (OUT / f"moo_{args.optimizer}_{args.network}_{args.method}.json").write_text(json.dumps(rec, indent=1) + "\n")
    put_first(args.pending, jobs)
    print(f"[stage 2] {args.optimizer} {args.network} {args.method}: {len(jobs)} jobs queued", flush=True)


if __name__ == "__main__":
    main()
