"""Print the full sweep's GPU queue lines, one shell command per line, in the order they run.

Order (the user's, 2026-12-08): 204 bands first, then RGB; within each, variety, then disease, then six heads.
Every line trains 5 seeds x 5 folds of one configuration and skips fold files already on disk, so the list can
be rerun after a stop. Pooled disease means all 998 leaves: red blotch through run_experiments.py, leafroll through
run_pooled_998.py (Cab Franc kept). Six heads train every head on all 998 leaves into *_all998 folders.

    .venv/bin/python tuning_grid/make_jobs.py            # every line
    .venv/bin/python tuning_grid/make_jobs.py six_heads  # one category: variety, disease or six_heads
"""
from __future__ import annotations

import argparse
from pathlib import Path

from grid import NEW, PLAN, flags, moo_sweep, sgd_flags

ROOT = Path(__file__).resolve().parents[1]
BACKBONES = ("small_cnn", "small_resnet", "small_cnn_eca", "small_cnn_cbam", "small_resnet_eca", "small_resnet_cbam")
METHODS = ("ls", "mgda", "mgda_gn", "mgda_ln", "mgda_lgn", "svdpga", "osnmfpga", "upgrad")   # run_moo.METHODS
NETWORKS = ("small_cnn", "small_resnet")
SETTINGS = [PLAN, *NEW]   # setting 1 = the plan's, 2-18 = the grid
PY = "../../.venv/bin/python -u"


def setting_flags(setting: tuple) -> str:
    """Flags of one AdamW setting; the plan's needs none."""
    return "" if setting == PLAN else " " + flags(setting)


def variety_jobs(bands: str) -> list[str]:
    """Every variety CNN (6 backbones x 2 poolings) at settings 1-18."""
    cd = f"cd {ROOT}/variety_classification/cnn && {PY} run_experiments.py --bands {bands}"
    return [f"{cd} --backbone {bb} --pooling {p}{setting_flags(s)}"
            for bb in BACKBONES for p in ("mean", "attention") for s in SETTINGS]


def disease_jobs(bands: str) -> list[str]:
    """Every disease CNN at settings 1-18: within Baco, Chardonnay, Vidal (both diseases); pooled red blotch and
    pooled leafroll on all 998 leaves. Each line trains both poolings."""
    within = f"cd {ROOT}/disease_classification/within_variety_disease_cnn && {PY} run_within_variety.py"
    pooled = f"cd {ROOT}/disease_classification/cnn && {PY}"
    jobs = []
    for bb in BACKBONES:
        for s in SETTINGS:
            f = f"--bands {bands} --backbone {bb} --pooling mean attention{setting_flags(s)}"
            jobs += [f"{within} {f}",
                     f"{pooled} run_experiments.py --variety all --task red_blotch {f}",
                     f"{pooled} run_pooled_998.py --variety all --task leafroll {f}"]
    return jobs


def six_head_jobs(bands: str) -> list[str]:
    """Every six-head method at every learning rate of the sweep (weight decay and dropout fixed), one line per fold."""
    cd = f"cd {ROOT}/moo_single_task_learning && PYTHONPATH=../../torchjd/src ../.venv/bin/python -u run_moo.py"
    jobs = []
    for net in NETWORKS:
        for opt in ("adamw", "sgd"):
            for s in moo_sweep(opt):
                fl = flags(s) if opt == "adamw" else sgd_flags(s)
                jobs += [f"{cd} --network {net} --optimizer {opt} --method {m} --bands {bands} {fl} "
                         f"--seeds 0 1 2 3 4 --folds {k}" for m in METHODS for k in range(5)]
    return jobs


def all_jobs(category: str | None = None) -> list[str]:
    """The whole sweep in run order, or one category of it."""
    make = {"variety": variety_jobs, "disease": disease_jobs, "six_heads": six_head_jobs}
    return [j for bands in ("all", "rgb") for c, fn in make.items() if category in (None, c) for j in fn(bands)]


def main() -> None:
    """Print the queue lines."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("category", nargs="?", choices=["variety", "disease", "six_heads"])
    print("\n".join(all_jobs(ap.parse_args().category)))


if __name__ == "__main__":
    main()
