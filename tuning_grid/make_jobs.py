"""Print the tuning grids' GPU queue lines, one shell command per line: disease, MOO (AdamW, SGD), variety."""
from __future__ import annotations

import argparse
from pathlib import Path

from grid import NEW, SGD_SETTINGS, flags, sgd_flags

ROOT = Path(__file__).resolve().parents[1]
NETWORKS = ("small_cnn", "small_resnet")
MOO_METHODS = ("ls", "mgda", "mgda_gn", "mgda_ln", "mgda_lgn", "svdpga", "osnmfpga", "upgrad")   # run_moo.METHODS


def disease_jobs() -> list[str]:
    """Every new setting on both networks, mean pooling, 5 seeds (the plan's setting has run already).

    Per setting and network: the three within-variety models (leafroll and red blotch), the all-998 pool
    (leafroll on Baco + Chardonnay + Vidal, red blotch on all), and red blotch trained without Cab Franc.

    :return: Shell commands, small CNN first.
    :rtype: list[str]
    """
    within = ROOT / "disease_classification" / "within_variety_disease_cnn"
    pooled = ROOT / "disease_classification" / "cnn"
    py = "../../.venv/bin/python -u"
    jobs = []
    for net in NETWORKS:
        for s in NEW:
            f = f"--backbone {net} --pooling mean {flags(s)}"
            jobs += [f"cd {within} && {py} run_within_variety.py {f}",
                     f"cd {pooled} && {py} run_experiments.py --variety all {f}",
                     f"cd {pooled} && {py} run_experiments.py --variety baco_chardonnay_vidal --task red_blotch {f}"]
    return jobs


def moo_jobs(pending: Path) -> list[str]:
    """MOO with AdamW: seed 0 of every new setting, then stage 2, per network and method.

    Stage 2 (moo_stage2.py) chooses each test row's setting from the seed-0 validation losses and puts
    seeds 1-4 of the winners at the front of the queue. The plan's setting comes from the plan's own
    MOO runs, which are queued before these.

    :param pending: The GPU queue's pending.txt, which stage 2 adds its jobs to.
    :type pending: Path
    :return: Shell commands, small CNN first.
    :rtype: list[str]
    """
    moo = ROOT / "moo_single_task_learning"
    jobs = []
    for net in NETWORKS:
        for m in MOO_METHODS:
            jobs += [f"cd {moo} && PYTHONPATH=../../torchjd/src ../.venv/bin/python -u run_moo.py --network {net} "
                     f"--optimizer adamw --method {m} {flags(s)} --seeds 0" for s in NEW]
            jobs.append(f"cd {ROOT} && .venv/bin/python -u tuning_grid/moo_stage2.py --network {net} --method {m} "
                        f"--pending {pending}")
    return jobs


def moo_sgd_jobs(pending: Path) -> list[str]:
    """MOO with SGD: seed 0 of all 30 SGD settings, then stage 2, per network and method (LS included).

    No SGD setting has run before (the plan's SGD runs were replaced by this grid), so stage 2 queues
    seeds 1-4 of every winner.

    :param pending: The GPU queue's pending.txt, which stage 2 adds its jobs to.
    :type pending: Path
    :return: Shell commands, small CNN first.
    :rtype: list[str]
    """
    moo = ROOT / "moo_single_task_learning"
    jobs = []
    for net in NETWORKS:
        for m in MOO_METHODS:
            jobs += [f"cd {moo} && PYTHONPATH=../../torchjd/src ../.venv/bin/python -u run_moo.py --network {net} "
                     f"--optimizer sgd --method {m} {sgd_flags(s)} --seeds 0" for s in SGD_SETTINGS]
            jobs.append(f"cd {ROOT} && .venv/bin/python -u tuning_grid/moo_stage2.py --network {net} --method {m} "
                        f"--optimizer sgd --pending {pending}")
    return jobs


def rgb_sgd_jobs(pending: Path) -> list[str]:
    """The step that queues SGD on RGB: per network, the best SGD method and LS with their 204-band choices.

    :param pending: The GPU queue's pending.txt, which the step adds its jobs to.
    :type pending: Path
    :return: One shell command per network.
    :rtype: list[str]
    """
    return [f"cd {ROOT} && .venv/bin/python -u tuning_grid/moo_rgb.py --network {net} --pending {pending}"
            for net in NETWORKS]


def variety_jobs() -> list[str]:
    """Every new setting on both networks, mean pooling, 5 seeds, the 4-class variety CNN on all 998 leaves.

    :return: Shell commands, small CNN first.
    :rtype: list[str]
    """
    variety = ROOT / "variety_classification" / "cnn"
    return [f"cd {variety} && ../../.venv/bin/python -u run_experiments.py --bands all --backbone {net} "
            f"--pooling mean {flags(s)}" for net in NETWORKS for s in NEW]


def main() -> None:
    """Print one part of the grid's queue lines."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("part", choices=("disease", "moo", "moo_sgd", "variety", "rgb_sgd"))
    ap.add_argument("--pending", type=Path, help="the GPU queue's pending.txt (needed for moo, moo_sgd and rgb_sgd)")
    args = ap.parse_args()
    if args.part in ("moo", "moo_sgd", "rgb_sgd") and args.pending is None:
        ap.error(f"{args.part} needs --pending")
    jobs = {"disease": disease_jobs, "variety": variety_jobs, "moo": lambda: moo_jobs(args.pending),
            "moo_sgd": lambda: moo_sgd_jobs(args.pending), "rgb_sgd": lambda: rgb_sgd_jobs(args.pending)}[args.part]()
    print("\n".join(jobs))


if __name__ == "__main__":
    main()
