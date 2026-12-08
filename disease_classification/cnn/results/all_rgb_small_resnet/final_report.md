# Disease CNN: small ResNet, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (RGB)* | 0.573 [0.546, 0.599] | 0.427 [0.401, 0.464] | 0.622 [0.595, 0.647] | 0.545 · 0.447 | 0.599 · 0.598 | 0.630 · 0.612 | 0.567 · 0.297 | 0.583 · 0.410 |
| **small ResNet, attention pool** | 0.630 [0.606, 0.652] | 0.423 [0.400, 0.457] | 0.633 [0.609, 0.656] | 0.637 · 0.465 | 0.646 · 0.604 | 0.677 · 0.541 | 0.544 · 0.295 | 0.642 · 0.408 |
| **small ResNet, mean pool** | 0.596 [0.572, 0.621] | 0.429 [0.403, 0.466] | 0.620 [0.596, 0.643] | 0.597 · 0.468 | 0.648 · 0.598 | 0.574 · 0.529 | 0.554 · 0.301 | 0.610 · 0.417 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.458 · 0.412 | 0.445 · 0.468 | 0.497 · 0.117 |
| **small ResNet, attention pool** | 0.482 · 0.413 | 0.466 · 0.448 | 0.512 · 0.132 |
| **small ResNet, mean pool** | 0.453 · 0.431 | 0.437 · 0.460 | 0.505 · 0.116 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.683 [0.660, 0.706] | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet, attention pool** | 0.671 [0.653, 0.690] | 0.837 [0.826, 0.847] | 0.744 [0.730, 0.759] | 0.619 · 0.872 | 0.667 · 0.848 | 0.709 · 0.903 | 0.631 · 0.765 | 0.719 · 0.852 |
| **small ResNet, mean pool** | 0.671 [0.651, 0.690] | 0.832 [0.821, 0.844] | 0.738 [0.723, 0.753] | 0.626 · 0.867 | 0.685 · 0.842 | 0.682 · 0.883 | 0.635 · 0.755 | 0.706 · 0.833 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet, attention pool** | 0.514 · 0.559 | 0.545 · 0.951 | 0.517 · 0.476 | 0.520 · 0.739 |
| **small ResNet, mean pool** | 0.509 · 0.539 | 0.549 · 0.949 | 0.528 · 0.465 | 0.500 · 0.742 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (RGB)* | 0.585 [0.559, 0.611] | 0.637 [0.607, 0.670] | 0.615 [0.587, 0.642] | 0.582 · 0.736 | 0.615 · 0.656 | 0.654 · 0.738 | 0.527 · 0.549 | 0.592 · 0.542 |
| **small ResNet, attention pool** | 0.593 [0.573, 0.615] | 0.663 [0.641, 0.691] | 0.651 [0.633, 0.671] | 0.585 · 0.745 | 0.603 · 0.700 | 0.586 · 0.786 | 0.526 · 0.549 | 0.651 · 0.610 |
| **small ResNet, mean pool** | 0.591 [0.567, 0.613] | 0.661 [0.638, 0.686] | 0.644 [0.623, 0.664] | 0.588 · 0.744 | 0.630 · 0.677 | 0.555 · 0.729 | 0.526 · 0.554 | 0.624 · 0.616 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet, attention pool** | 0.514 · 0.559 | 0.517 · 0.476 | 0.520 · 0.739 |
| **small ResNet, mean pool** | 0.509 · 0.539 | 0.528 · 0.465 | 0.500 · 0.742 |
