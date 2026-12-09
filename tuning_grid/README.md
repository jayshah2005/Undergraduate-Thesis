# Tuning grid

Which training setting does each model get, and does tuning it per fold change the scores? This folder holds the
settings every model is trained at, the queue lines of the full sweep, and set 2 of the results.

## The settings ([grid.py](grid.py))

- **Single-task CNNs (variety and disease):** 18 AdamW settings. Setting 1 is the plan's (learning rate 0.001,
  weight decay 0.01, dropout 0.5); settings 2–18 are the rest of learning rate {0.0003, 0.001, 0.003} × weight
  decay {0.0001, 0.01, 0.1} × dropout {0.25, 0.5}.
- **Six heads:** weight decay and dropout fixed (`MOO_FIXED`), learning rate swept (`moo_sweep`):
  - AdamW: weight decay 0.1, dropout 0.25, learning rate {0.0003, 0.001, 0.003} (settings 6, 11, 17);
  - SGD, momentum 0.9: weight decay 0.005, dropout 0.25, learning rate {0.001, 0.003, 0.01, 0.03, 0.1} (S5, S11,
    S17, S23, S29 of the 30-setting SGD grid).

  The fixed values come from the earlier full six-head grid (AdamW settings 1–18, SGD S1–S30, seed 0): dropout
  0.25 had the lowest validation loss most often with both optimizers, weight decay 0.005 with SGD; AdamW's
  weight decay was a near-tie, with 0.1 the smallest median excess loss. Those runs stay on disk, off the pages.
  The SGD rates differ by method because the methods' steps differ in size: LS sums six gradients, MGDA takes
  their shortest mix, PGA takes a fixed length.

Everything else is the same for every setting: batch 8, rotations and flips, up to 80 epochs with early stopping
on the validation row's loss (patience 15), class-weighted loss, 5 seeds × 5 folds.

## The full sweep ([make_jobs.py](make_jobs.py))

Every model at every setting, on 204 bands and RGB:

| category | models | settings |
|---|---|---|
| variety | 12 CNNs (6 backbones × mean / attention pooling) | 1–18 |
| disease | the same 12 CNNs; within Baco, Chardonnay, Vidal and pooled (all 998 leaves), both diseases | 1–18 |
| six heads | small CNN and small ResNet × AdamW / SGD × 8 aggregators | the learning-rate sweep |

Pooled disease means all 998 leaves, trained and scored. Pooled red blotch runs through
`disease_classification/cnn/run_experiments.py`; pooled leafroll keeps Cab Franc, so it runs through
`disease_classification/cnn/run_pooled_998.py` into `results/all998…` folders. Six heads train every head on all
998 leaves, into `results/…_all998` folders.

    .venv/bin/python tuning_grid/make_jobs.py            # every queue line, in run order
    .venv/bin/python tuning_grid/make_jobs.py six_heads  # one category: variety, disease or six_heads

The order is 204 bands, then RGB; within each, variety, then disease, then six heads. Each line skips the fold
files already on disk, so the list can be run again after a stop.

## Choosing a setting per fold (set 2, [score_grid.py](score_grid.py))

Each test fold takes the setting with the lowest validation loss on its own validation row: for each seed the
lowest loss reached in training, then the mean over the 5 seeds. The test row chooses nothing, so its score stays
honest. The choice is not averaged over folds, because each row is another fold's validation row: averaging would
let a row's own leaves help choose the setting it is scored with ([Varma & Simon 2006](https://pmc.ncbi.nlm.nih.gov/articles/PMC1397873/);
[Cawley & Talbot 2010](https://www.jmlr.org/papers/v11/cawley10a.html)). One validation row of about 50 leaves
per variety is a noisy judge, so the chosen setting is the best guess per row, not a recommendation.

    .venv/bin/python tuning_grid/score_grid.py   # writes ../RESULTS_TUNED.md (set 2)

A method shows as pending until every setting it chooses from has 5 seeds on all 5 folds. The category pages
(`*/RESULTS.md`) show the same set 2 rows.

`results/ran_on_bmds.tsv` records the jobs the second GPU ran. `results/moo_*.json` are the choices of the earlier
six-head grid (seed 0, then seeds 1–4 of the winners), kept as a record.
