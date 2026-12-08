# Disease CNN: small ResNet + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.410 [0.373, 0.451] | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet + ECA, attention pool** | 0.542 [0.503, 0.577] | 0.477 [0.439, 0.531] | 0.515 [0.479, 0.552] | 0.530 · 0.608 | 0.449 · 0.544 | 0.500 · 0.324 | 0.450 · 0.189 | 0.500 · 0.421 |
| **small ResNet + ECA, mean pool** | 0.519 [0.474, 0.563] | 0.453 [0.420, 0.512] | 0.539 [0.501, 0.579] | 0.363 · 0.468 | 0.389 · 0.449 | 0.500 · 0.308 | 0.500 · 0.210 | 0.523 · 0.476 |

Fold k tests on row Rk of Baco; the next row (R1 after R5) is validation and the other 3 train.

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.522 [0.458, 0.590] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.526 [0.475, 0.576] | 0.584 [0.538, 0.651] | 0.542 [0.484, 0.603] | 0.589 · 0.776 | 0.505 · 0.629 | 0.365 · 0.490 | 0.660 · 0.777 | 0.421 · 0.438 |
| **small ResNet + ECA, mean pool** | 0.529 [0.481, 0.581] | 0.618 [0.567, 0.687] | 0.566 [0.508, 0.627] | 0.601 · 0.782 | 0.495 · 0.677 | 0.411 · 0.504 | 0.600 · 0.734 | 0.482 · 0.493 |

Fold k tests on row Rk of Baco; the next row (R1 after R5) is validation and the other 3 train.
