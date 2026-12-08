# Disease CNN: CNN + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (RGB)* | 0.573 [0.546, 0.599] | 0.427 [0.401, 0.464] | 0.622 [0.595, 0.647] | 0.545 · 0.447 | 0.599 · 0.598 | 0.630 · 0.612 | 0.567 · 0.297 | 0.583 · 0.410 |
| **CNN + ECA, attention pool** | 0.615 [0.591, 0.638] | 0.408 [0.383, 0.442] | 0.614 [0.589, 0.637] | 0.587 · 0.452 | 0.642 · 0.571 | 0.658 · 0.520 | 0.540 · 0.295 | 0.626 · 0.422 |
| **CNN + ECA, mean pool** | 0.608 [0.582, 0.632] | 0.412 [0.390, 0.445] | 0.624 [0.600, 0.646] | 0.611 · 0.458 | 0.648 · 0.596 | 0.628 · 0.517 | 0.536 · 0.324 | 0.614 · 0.434 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.458 · 0.412 | 0.445 · 0.468 | 0.497 · 0.117 |
| **CNN + ECA, attention pool** | 0.467 · 0.388 | 0.466 · 0.440 | 0.501 · 0.114 |
| **CNN + ECA, mean pool** | 0.453 · 0.397 | 0.442 · 0.434 | 0.523 · 0.140 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.683 [0.660, 0.706] | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN + ECA, attention pool** | 0.674 [0.654, 0.693] | 0.835 [0.825, 0.847] | 0.748 [0.734, 0.763] | 0.617 · 0.876 | 0.680 · 0.858 | 0.698 · 0.901 | 0.640 · 0.760 | 0.714 · 0.829 |
| **CNN + ECA, mean pool** | 0.672 [0.652, 0.691] | 0.837 [0.827, 0.848] | 0.752 [0.738, 0.767] | 0.628 · 0.876 | 0.679 · 0.853 | 0.699 · 0.905 | 0.627 · 0.748 | 0.715 · 0.845 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + ECA, attention pool** | 0.494 · 0.532 | 0.561 · 0.947 | 0.528 · 0.509 | 0.518 · 0.741 |
| **CNN + ECA, mean pool** | 0.497 · 0.524 | 0.557 · 0.942 | 0.517 · 0.527 | 0.507 · 0.757 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (RGB)* | 0.585 [0.559, 0.611] | 0.637 [0.607, 0.670] | 0.615 [0.587, 0.642] | 0.582 · 0.736 | 0.615 · 0.656 | 0.654 · 0.738 | 0.527 · 0.549 | 0.592 · 0.542 |
| **CNN + ECA, attention pool** | 0.592 [0.569, 0.616] | 0.655 [0.630, 0.683] | 0.653 [0.632, 0.674] | 0.565 · 0.744 | 0.607 · 0.708 | 0.585 · 0.770 | 0.532 · 0.548 | 0.643 · 0.606 |
| **CNN + ECA, mean pool** | 0.590 [0.568, 0.612] | 0.670 [0.648, 0.698] | 0.663 [0.642, 0.683] | 0.582 · 0.751 | 0.608 · 0.692 | 0.595 · 0.787 | 0.512 · 0.527 | 0.639 · 0.644 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + ECA, attention pool** | 0.494 · 0.532 | 0.528 · 0.509 | 0.518 · 0.741 |
| **CNN + ECA, mean pool** | 0.497 · 0.524 | 0.517 · 0.527 | 0.507 · 0.757 |
