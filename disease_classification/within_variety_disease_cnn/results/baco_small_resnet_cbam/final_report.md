# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.468 [0.402, 0.538] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + CBAM, attention pool** | 0.545 [0.505, 0.584] | 0.486 [0.454, 0.543] | 0.544 [0.516, 0.573] | 0.507 · 0.660 | 0.502 · 0.564 | 0.500 · 0.433 | 0.488 · 0.196 | 0.500 · 0.514 |
| **small ResNet + CBAM, mean pool** | 0.553 [0.546, 0.556] | 0.504 [0.474, 0.558] | 0.574 [0.556, 0.594] | 0.500 · 0.678 | 0.478 · 0.522 | 0.500 · 0.467 | 0.500 · 0.195 | 0.500 · 0.539 |

Fold k tests on row Rk of Baco; the next row (R1 after R5) is validation and the other 3 train.

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.526 [0.453, 0.595] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.504 [0.456, 0.555] | 0.549 [0.512, 0.610] | 0.492 [0.438, 0.544] | 0.514 · 0.703 | 0.532 · 0.591 | 0.441 · 0.488 | 0.500 · 0.634 | 0.438 · 0.448 |
| **small ResNet + CBAM, mean pool** | 0.484 [0.450, 0.521] | 0.558 [0.521, 0.607] | 0.495 [0.453, 0.536] | 0.446 · 0.761 | 0.500 · 0.610 | 0.444 · 0.531 | 0.500 · 0.679 | 0.473 · 0.537 |

Fold k tests on row Rk of Baco; the next row (R1 after R5) is validation and the other 3 train.
