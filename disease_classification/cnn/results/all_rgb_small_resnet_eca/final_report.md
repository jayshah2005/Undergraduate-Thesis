# Disease CNN: small ResNet + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (RGB)* | 0.573 [0.546, 0.599] | 0.427 [0.401, 0.464] | 0.622 [0.595, 0.647] | 0.545 · 0.447 | 0.599 · 0.598 | 0.630 · 0.612 | 0.567 · 0.297 | 0.583 · 0.410 |
| **small ResNet + ECA, attention pool** | 0.605 [0.581, 0.628] | 0.410 [0.384, 0.447] | 0.610 [0.584, 0.635] | 0.625 · 0.468 | 0.640 · 0.618 | 0.670 · 0.539 | 0.542 · 0.300 | 0.588 · 0.436 |
| **small ResNet + ECA, mean pool** | 0.608 [0.586, 0.631] | 0.396 [0.376, 0.427] | 0.612 [0.588, 0.635] | 0.546 · 0.463 | 0.627 · 0.598 | 0.663 · 0.522 | 0.559 · 0.287 | 0.637 · 0.398 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.458 · 0.412 | 0.445 · 0.468 | 0.497 · 0.117 |
| **small ResNet + ECA, attention pool** | 0.470 · 0.411 | 0.454 · 0.448 | 0.503 · 0.109 |
| **small ResNet + ECA, mean pool** | 0.474 · 0.400 | 0.450 · 0.423 | 0.500 · 0.153 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.683 [0.660, 0.706] | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet + ECA, attention pool** | 0.676 [0.657, 0.694] | 0.837 [0.827, 0.848] | 0.747 [0.733, 0.761] | 0.668 · 0.882 | 0.667 · 0.852 | 0.723 · 0.901 | 0.633 · 0.752 | 0.703 · 0.852 |
| **small ResNet + ECA, mean pool** | 0.678 [0.660, 0.696] | 0.834 [0.824, 0.845] | 0.745 [0.731, 0.760] | 0.614 · 0.878 | 0.681 · 0.849 | 0.725 · 0.900 | 0.644 · 0.745 | 0.713 · 0.834 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet + ECA, attention pool** | 0.507 · 0.545 | 0.493 · 0.945 | 0.520 · 0.482 | 0.515 · 0.751 |
| **small ResNet + ECA, mean pool** | 0.489 · 0.537 | 0.553 · 0.944 | 0.531 · 0.499 | 0.527 · 0.755 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (RGB)* | 0.585 [0.559, 0.611] | 0.637 [0.607, 0.670] | 0.615 [0.587, 0.642] | 0.582 · 0.736 | 0.615 · 0.656 | 0.654 · 0.738 | 0.527 · 0.549 | 0.592 · 0.542 |
| **small ResNet + ECA, attention pool** | 0.593 [0.574, 0.614] | 0.670 [0.647, 0.698] | 0.654 [0.635, 0.673] | 0.614 · 0.763 | 0.596 · 0.704 | 0.608 · 0.777 | 0.526 · 0.541 | 0.640 · 0.630 |
| **small ResNet + ECA, mean pool** | 0.594 [0.573, 0.616] | 0.670 [0.647, 0.695] | 0.653 [0.633, 0.672] | 0.561 · 0.762 | 0.624 · 0.706 | 0.599 · 0.770 | 0.546 · 0.532 | 0.626 · 0.613 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet + ECA, attention pool** | 0.507 · 0.545 | 0.520 · 0.482 | 0.515 · 0.751 |
| **small ResNet + ECA, mean pool** | 0.489 · 0.537 | 0.531 · 0.499 | 0.527 · 0.755 |
