# Analysis plan

What is run and how it is scored, as of 2026-12-08. The first plan, fixed on 2026-11-25 before the runs, is in git
history (`384989d4`, last changed at `127dbf1b`); what changed since is listed at the end.

## Data, the same for every model

- 998 leaves; 204 bands, or pseudo-RGB (the bands nearest 640 / 550 / 460 nm). Labels: the FINAL 2026 virus tests.
- Each pixel is normalized over its own bands (`helpers/cnn_common.normalize_pixels`): SNV over 204 bands, normalized
  rgb (each band / R+G+B; Gevers & Smeulders 1999) over the 3 RGB bands. CNNs see the pixels on a 212 px canvas;
  logistic regression sees each leaf's mean of the same pixels.
- Folds: fold k tests field row Rk, validates on R(k+1) and trains on the other 3 rows (of every variety in a pool).
- Leaf sets for disease: **within a variety** (Baco, Chardonnay, Vidal; Cab Franc has too few positives or
  negatives), or **pooled = all 998 leaves, trained and scored, for every model and both diseases**. Pooled
  leafroll keeps Cab Franc, which has 1 leafroll leaf in 250.

## Models

| category | leaves | models |
|---|---|---|
| Variety (4 classes) | all 998 | logistic regression; 12 CNNs: small CNN and small ResNet, each plain / + ECA / + CBAM, × mean / attention pooling |
| Disease (leafroll and red blotch, always separately) | within Baco, Chardonnay, Vidal; pooled (all 998) | logistic regression; the same 12 CNNs; on pooled sets also the variety-only rule |
| Six heads (4 varieties, red blotch, leafroll in one network) | all 998, every head | small CNN and small ResNet (attention pooling) × AdamW and SGD × LS, MGDA, MGDA-GN, -LN, -LGN, SVD-PGA, OSNMF-PGA, UPGrad |

Every model runs on 204 bands and on RGB, with 5 seeds (seed = 100 · s + fold).

## Training

- **Shared by every CNN:** batch 8, random 90° rotations and flips, up to 80 epochs, early stopping on the
  validation row's loss with patience 15. Disease and six-head losses weight each class equally.
- **Single-task CNNs:** 18 AdamW settings each. Setting 1 is the plan's (learning rate 0.001, weight decay 0.01,
  dropout 0.5); settings 2–18 are the rest of learning rate {0.0003, 0.001, 0.003} × weight decay {0.0001, 0.01,
  0.1} × dropout {0.25, 0.5} (`tuning_grid/grid.py`).
- **Six heads:** weight decay and dropout are fixed, and only the learning rate is swept.
  - AdamW: weight decay 0.1, dropout 0.25, learning rate {0.0003, 0.001, 0.003}.
  - SGD (momentum 0.9): weight decay 0.005, dropout 0.25, learning rate {0.001, 0.003, 0.01, 0.03, 0.1}.
  - The fixed values come from an earlier full grid (AdamW 18 settings, SGD 30, seed 0): dropout 0.25 had the
    lowest validation loss most often with both optimizers, weight decay 0.005 with SGD; AdamW's weight decay was a
    near-tie, with 0.1 the smallest median excess loss.
  - One checkpoint for every task: the epoch with the lowest summed validation loss of all six heads, so each
    model is one network for all tasks (each task's own best epoch is also saved, not used). Every aggregator
    computes in float64.
- **Logistic regression:** standardized, class-balanced, fitted on the 3 training rows; C from {1e-5, …, 1e3}
  chosen by the validation row's class-balanced log-loss.

## Scores

- **Balanced accuracy** (main): the mean recall over classes; a leaf is called positive at P ≥ 0.5 (disease) or
  given its most likely variety. Chance: 0.5 for disease, 0.25 for variety.
- **AUPRC** (average precision): chance is the share of positive leaves (variety: one-vs-rest, averaged).
- Each seed is scored alone: one confusion matrix (and one ranking for AUPRC) over the 5 test rows. Reported as
  mean ± SD (sample SD) over the 5 seeds; single fits (logistic regression, the rule) show one value. Changed
  2026-12-17 at the supervisor's request; before, the seeds' probabilities were averaged first and shown with 95%
  intervals from 2000 resamples of leaves within each row × class cell.
- **Reference for pooled disease: the variety-only rule.** Each variety's disease rate on the training rows, as P
  with the same class weighting as the losses; it uses no spectrum. A pooled model has to beat it to show more than
  the varieties' different disease rates. Within one variety it is exactly chance.

## Two sets of results

- **Set 1, `RESULTS.md`:** each method (network, pooling, optimizer, aggregator, bands, leaves) keeps one setting on
  every fold: the one with the lowest validation loss (mean over seeds, then over the 5 folds). The validation rows
  are other folds' test rows; the professor accepted this for set 1.
- **Set 2, `RESULTS_TUNED.md`:** each fold takes the setting with the lowest validation loss on its own validation
  row (mean over the 5 seeds), so the test rows choose nothing. Single-task CNNs choose among settings 1–18, six
  heads among their learning rates.
- No model is picked from across methods. Each category folder has its own `RESULTS.md` with both sets.

## Changed since the first plan

| date | change |
|---|---|
| 2026-11-26 | tuning grid added (settings 2–18); the six-head SGD rate is chosen per fold instead of averaged over folds |
| 2026-12-07 | results in two sets (above) |
| 2026-12-08 | pooled always means all 998 leaves, trained and scored: pooled leafroll keeps Cab Franc (single-task and six-head); "pooled without Cab Franc", "scored without Cab Franc" and the 748-leaf pooled leafroll were dropped |
| 2026-12-08 | six heads: weight decay and dropout fixed, learning rate swept, 5 seeds everywhere; their plan setting and full grid stay on disk, off the pages |
| 2026-12-08 | every CNN tuned on settings 1–18, on 204 bands and RGB |
| 2026-12-08 | scores shown: balanced accuracy and AUPRC only (AUC dropped) |
| 2026-12-08 | six heads scored at one checkpoint for all tasks (lowest summed loss of the six heads), not each task's own best epoch |
| 2026-12-08 | the ✓/✗ paired comparisons (`COMPARISONS.md`, `tuning_grid/RESULTS.md`) were removed; paired tests for the paper's claims will be a short page built after the runs |
