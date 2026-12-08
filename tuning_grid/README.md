# Tuning grid

Does another AdamW learning rate, weight decay or dropout score better on held-out rows than the setting
every model in [ANALYSIS_PLAN.md](../ANALYSIS_PLAN.md) uses (lr 1e-3, weight decay 1e-2, dropout 0.5)? And
which SGD setting suits each MOO method?

This is an extra analysis, decided on 2026-11-26 after the plan's 204-band results. It is not part of the
plan's comparisons.

## The grid

[grid.py](grid.py) has two grids:
- **AdamW:** learning rate {3e-4, 1e-3, 3e-3} × weight decay {1e-4, 1e-2, 1e-1} × dropout {0.25, 0.5},
  so 18 settings. The plan's setting is one of them and is not rerun.
- **SGD (MOO only):** the plan's 5 SGD rates {0.001, 0.003, 0.01, 0.03, 0.1} × weight decay {5e-5, 5e-4,
  5e-3} × dropout {0.25, 0.5}, so 30 settings. It covers all 5 rates because the methods' steps differ in
  size: LS sums six gradients, MGDA takes their shortest mix, PGA takes a fixed length. On 2026-11-26 LS
  chose 0.003; its validation loss was 2.61 at 0.03 and 4.22 at 0.1.

The SGD grid replaces the plan's SGD learning-rate selection. That selection averaged the validation loss
over the 5 folds, so a row's own labels helped choose the rate it was then tested with.

In both grids everything else stays as in the plan:
- batch 8, rotations and flips;
- up to 80 epochs, stopping early on the validation row's loss (patience 15);
- class-weighted loss, the same folds and seeds.

What runs, 204 bands first:

| models | runs per setting |
|---|---|
| disease, within Baco, Chardonnay and Vidal; pooled (all 998, and red blotch trained without Cab Franc) | small CNN and small ResNet, mean pooling, 5 seeds |
| MOO, AdamW, all 8 methods | small CNN and small ResNet, attention pooling (as in the plan), seed 0, then seeds 1–4 of the winners |
| MOO, SGD, all 8 methods (LS too, so each method has its own best setting) | the same |
| variety | small CNN and small ResNet, mean pooling, 5 seeds |
| extra, added 2026-11-28: disease, red blotch on all 998 leaves | CNN + CBAM, mean pooling, 5 seeds (`--task red_blotch --backbone small_cnn_cbam`) |

The CBAM row was added after the grid, at the user's request, because CNN + CBAM was the one disease
model at 0.70 (0.702). It was chosen by its test score, so its tuned result is likely optimistic.

Mean pooling stands in for both poolings in the single-task models; the plan's runs found the two
equivalent.

## Choosing a setting

Each test row picks its own setting. The rule was fixed before the runs:
- **Single-task models:** the lowest validation loss on that fold's validation row, averaged over the 5 seeds.
  Each seed's loss is taken at its stopping epoch, the same loss early stopping already minimises.
- **MOO:** the lowest seed-0 validation loss, for each checkpoint choice (variety, red blotch, leafroll, all
  six heads). [moo_stage2.py](moo_stage2.py) then queues seeds 1–4 of each winner and records the choices
  in `results/moo_<network>_<method>.json`.

The test row chooses nothing, so its score stays honest. The setting is not averaged over folds, because
each row is another fold's validation row: averaging would let a row's own leaves help choose the setting
it is scored with. Choosing on the same data you report inflates the score; choosing inside the training
data keeps the estimate close to an independent test ([Varma & Simon 2006](https://pmc.ncbi.nlm.nih.gov/articles/PMC1397873/);
[Cawley & Talbot 2010](https://www.jmlr.org/papers/v11/cawley10a.html)). One validation row of ~50 leaves
is a noisy judge, so the chosen setting is the best guess per row, not a recommendation.

## Running it

The training scripts take `--lr`, `--weight-decay` and `--dropout`, and MOO also takes `--seeds` and
`--folds`. A setting other than the plan's goes to its own results folder, e.g.
`chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet`; the plan's folders keep their names.
[make_jobs.py](make_jobs.py) prints the queue lines:

    .venv/bin/python tuning_grid/make_jobs.py disease
    .venv/bin/python tuning_grid/make_jobs.py moo --pending <queue's pending.txt>
    .venv/bin/python tuning_grid/make_jobs.py moo_sgd --pending <queue's pending.txt>
    .venv/bin/python tuning_grid/make_jobs.py variety
    .venv/bin/python tuning_grid/make_jobs.py rgb_sgd --pending <queue's pending.txt>

On RGB, [moo_rgb.py](moo_rgb.py) reruns the best SGD method and LS with the settings each row chose on 204
bands, 5 seeds. The best method is the one with the lowest mean chosen validation loss of all six heads.
This average over rows only picks which method is rerun; it never picks a row's setting.

[score_grid.py](score_grid.py) scores the tuned models in [RESULTS.md](RESULTS.md) and writes set 2 of the
repo's results, [../RESULTS_TUNED.md](../RESULTS_TUNED.md): every method with a full grid, tuned per fold. Each tuned model is
compared with the plan's setting, with logistic regression and, for pooled sets, with the variety-only
rule. It uses the panels, resamples and two-part rule of [COMPARISONS.md](../COMPARISONS.md):

    .venv/bin/python tuning_grid/score_grid.py

A tuned model shows as pending until all 18 settings have finished. So far it covers disease; MOO and
variety are added when their grids finish.
