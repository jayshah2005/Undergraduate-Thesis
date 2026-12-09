"""Pooled leafroll on all 998 leaves: run_experiments.py with Cab Franc kept in training and testing.

run_experiments.py drops a variety with fewer than 5 positive or negative leaves from a task (usable_leaves), so
its pooled leafroll trains and tests on 748 leaves (Cab Franc has 1 leafroll leaf in 250). Since 2026-12-08 every
pooled model trains and is scored on all 998 leaves. This wrapper swaps usable_leaves for "every leaf" and writes
to results/all998[...] instead of results/all[...], so the 748-leaf runs stay as they were.

It does not edit run_experiments.py or train.py: the six-head runner (run_moo.py) records their sha256 per results
folder and refuses to add runs if they change. Pooled red blotch already uses all 998 leaves, so it keeps running
through run_experiments.py; this script runs leafroll only. Flags are run_experiments.py's.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_experiments as RE  # noqa: E402

TAG = "all998"


def every_leaf(meta, y: np.ndarray) -> np.ndarray:
    """usable_leaves without the 5-per-class rule: every leaf of the pool counts.

    :return: True for every leaf, length n.
    :rtype: np.ndarray
    """
    return np.ones(len(y), dtype=bool)


def main() -> None:
    """Train pooled leafroll on all 998 leaves into results/all998[_rgb][grid suffix][_backbone]."""
    args = RE.parse_args(list(RE.POOLS), RE.DEFAULT_POOL, "must be all: leafroll pooled over all 998 leaves")
    if args.variety != "all" or args.task != ["leafroll"]:
        raise SystemExit("run_pooled_998.py is for --variety all --task leafroll only; red blotch uses run_experiments.py")
    root = RE.results_root(args.smoke, args.dropout, args.variety, not args.no_augmentation, args.bands,
                           backbone=args.backbone, lr=args.lr, weight_decay=args.weight_decay)
    assert root.name.startswith("all"), root
    root = root.with_name(TAG + root.name[len("all"):])
    # run() and run_cnn() look usable_leaves up in run_experiments at call time; check_task and the logged
    # logistic-regression baseline look it up in logistic_regression
    RE.usable_leaves = every_leaf
    sys.modules["logistic_regression"].usable_leaves = every_leaf
    log = RE.get_logger(f"disease_cnn_{root.name}",
                        log_file=None if args.smoke else RE.LOGS / f"{RE.log_name(root, args.pooling)}.log")
    cfg, seeds, folds = RE.run_settings(args)
    RE.run(args.variety, args.bands, args.task, root, log, cfg, seeds, folds, args.pooling)
    log.info("[done] %s. Reports: report_runs.py (repo root)", root.relative_to(HERE))


if __name__ == "__main__":
    main()
