"""SGD on RGB: rerun the best SGD method and LS with the settings each test row chose on 204 bands, 5 seeds."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from moo_stage2 import MAX_DEFER, OUT, ROOT, defer, portable, put_first, run_jobs  # noqa: E402
import run_moo  # noqa: E402  (on the path through moo_stage2)


def best_method(network: str) -> tuple[str, dict]:
    """The SGD method (other than LS) whose per-row choices reached the lowest validation loss of all six heads.

    The score is the mean over the 5 test rows of the chosen setting's seed-0 loss (checkpoint "all").
    Averaging over rows here only picks which method is rerun on RGB, never a setting a row is scored with.

    :param network: A value of run_moo.NETWORKS.
    :type network: str
    :return: The method and each method's score.
    :rtype: tuple[str, dict]
    """
    j = list(run_moo.CHECKPOINTS).index("all")
    scores = {}
    for m in run_moo.METHODS:
        rec = json.loads((OUT / f"moo_sgd_{network}_{m}.json").read_text())
        chosen = np.array(rec["chosen_index"])
        losses = np.array(list(rec["seed0_val_loss"].values()))   # (settings, folds, checkpoints), grid order
        vals = np.array([losses[chosen[k, j], k, j] for k in range(chosen.shape[0])])
        scores[m] = float(np.mean(np.where(np.isfinite(vals), vals, np.inf)))   # a diverged row counts as worst
    best = min((m for m in scores if m != "ls"), key=scores.get)
    return best, scores


def main() -> None:
    """Pick the best SGD method and queue it and LS on RGB with their 204-band choices."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--network", choices=run_moo.NETWORKS, required=True)
    ap.add_argument("--pending", type=Path, required=True, help="the GPU queue's pending.txt")
    ap.add_argument("--defer", type=int, default=0, help="how often this step was already put back in the queue")
    args = ap.parse_args()

    try:
        best, scores = best_method(args.network)
    except FileNotFoundError as e:   # a stage-2 step of the SGD grid has not run yet
        if args.defer >= MAX_DEFER:
            raise
        again = (f"cd {ROOT} && .venv/bin/python -u tuning_grid/moo_rgb.py --network {args.network} "
                 f"--pending {args.pending} --defer {args.defer + 1}")
        print(f"[rgb] sgd {args.network}: {defer(args.pending, again, e.filename)}", flush=True)
        return
    jobs = []
    for m in (best, "ls"):
        chosen = np.array(json.loads((OUT / f"moo_sgd_{args.network}_{m}.json").read_text())["chosen_index"])
        jobs += run_jobs(args.network, m, "sgd", chosen, "0 1 2 3 4", bands="rgb", skip_plan=False)
    (OUT / f"moo_sgd_rgb_{args.network}.json").write_text(json.dumps(
        {"network": args.network, "best_method": best, "mean_chosen_val_loss_all": scores, "queued": portable(jobs)},
        indent=1) + "\n")
    put_first(args.pending, jobs)
    print(f"[rgb] sgd {args.network}: best method {best}; {len(jobs)} jobs queued", flush=True)


if __name__ == "__main__":
    main()
