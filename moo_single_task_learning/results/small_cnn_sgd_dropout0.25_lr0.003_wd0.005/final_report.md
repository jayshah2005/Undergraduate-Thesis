# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA: seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.910 [0.899, 0.921] | 0.948 [0.936, 0.960] | 0.975 [0.969, 0.980] | 0.705 · 0.714 | 0.975 · 0.991 | 1.000 · 1.000 | 0.925 · 0.967 | 0.945 · 1.000 |
| **six-head CNN, SGD, MGDA** | 0.853 [0.838, 0.869] | 0.912 [0.899, 0.924] | 0.956 [0.948, 0.962] | 0.610 · 0.648 | 0.885 · 0.957 | 0.980 · 0.999 | 0.955 · 0.977 | 0.835 · 0.928 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.671 [0.656, 0.687] | 0.523 [0.502, 0.549] | 0.710 [0.697, 0.721] | 0.634 · 0.591 | 0.711 · 0.639 | 0.677 · 0.456 | 0.520 · 0.336 | 0.679 · 0.449 |
| **six-head CNN, SGD, MGDA** | 0.573 [0.554, 0.593] | 0.442 [0.423, 0.467] | 0.650 [0.634, 0.665] | 0.540 · 0.498 | 0.686 · 0.620 | 0.524 · 0.498 | 0.539 · 0.232 | 0.655 · 0.450 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.490 · 0.525 | 0.587 · 0.584 | 0.512 · 0.130 |
| **six-head CNN, SGD, MGDA** | 0.453 · 0.450 | 0.422 · 0.463 | 0.500 · 0.107 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.721 [0.706, 0.737] | 0.494 [0.472, 0.520] | 0.768 [0.758, 0.779] | 0.744 · 0.589 | 0.781 · 0.634 | 0.751 · 0.454 | 0.571 · 0.321 | 0.645 · 0.345 |
| **six-head CNN, SGD, MGDA** | 0.623 [0.604, 0.642] | 0.418 [0.399, 0.444] | 0.721 [0.707, 0.735] | 0.554 · 0.435 | 0.757 · 0.604 | 0.537 · 0.490 | 0.621 · 0.219 | 0.710 · 0.435 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.490 · 0.525 | 0.412 · 0.006 | 0.587 · 0.584 | 0.512 · 0.130 |
| **six-head CNN, SGD, MGDA** | 0.453 · 0.450 | 0.460 · 0.005 | 0.422 · 0.463 | 0.500 · 0.107 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.679 [0.664, 0.692] | 0.847 [0.839, 0.855] | 0.750 [0.738, 0.762] | 0.573 · 0.869 | 0.678 · 0.850 | 0.738 · 0.905 | 0.662 · 0.761 | 0.718 · 0.887 |
| **six-head CNN, SGD, MGDA** | 0.703 [0.691, 0.715] | 0.856 [0.848, 0.864] | 0.767 [0.755, 0.778] | 0.666 · 0.828 | 0.691 · 0.866 | 0.752 · 0.904 | 0.671 · 0.786 | 0.733 · 0.875 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.488 · 0.536 | 0.549 · 0.961 | 0.558 · 0.456 | 0.486 · 0.683 |
| **six-head CNN, SGD, MGDA** | 0.501 · 0.530 | 0.549 · 0.966 | 0.544 · 0.477 | 0.498 · 0.708 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.585 [0.569, 0.602] | 0.631 [0.609, 0.658] | 0.632 [0.616, 0.648] | 0.515 · 0.728 | 0.567 · 0.586 | 0.615 · 0.768 | 0.555 · 0.515 | 0.646 · 0.668 |
| **six-head CNN, SGD, MGDA** | 0.609 [0.595, 0.624] | 0.658 [0.638, 0.684] | 0.658 [0.642, 0.675] | 0.591 · 0.710 | 0.596 · 0.652 | 0.655 · 0.799 | 0.562 · 0.551 | 0.633 · 0.595 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.488 · 0.536 | 0.558 · 0.456 | 0.486 · 0.683 |
| **six-head CNN, SGD, MGDA** | 0.501 · 0.530 | 0.544 · 0.477 | 0.498 · 0.708 |
