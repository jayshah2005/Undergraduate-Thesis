# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.882 [0.867, 0.896] | 0.942 [0.932, 0.951] | 0.974 [0.969, 0.978] | 0.585 · 0.666 | 0.965 · 1.000 | 0.950 · 0.980 | 0.950 · 0.985 | 0.960 · 0.998 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.881 [0.866, 0.895] | 0.934 [0.925, 0.944] | 0.972 [0.967, 0.976] | 0.590 · 0.658 | 0.955 · 0.997 | 0.975 · 0.997 | 0.950 · 0.982 | 0.935 · 0.989 |
| **six-head small ResNet, SGD, UPGrad** | 0.896 [0.884, 0.908] | 0.955 [0.949, 0.961] | 0.971 [0.967, 0.976] | 0.575 · 0.651 | 0.995 · 0.999 | 0.980 · 0.997 | 0.975 · 0.996 | 0.955 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.630 [0.610, 0.651] | 0.458 [0.435, 0.493] | 0.671 [0.649, 0.692] | 0.591 · 0.526 | 0.709 · 0.662 | 0.595 · 0.455 | 0.532 · 0.213 | 0.682 · 0.452 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.658 [0.641, 0.675] | 0.482 [0.461, 0.512] | 0.691 [0.671, 0.709] | 0.567 · 0.543 | 0.709 · 0.638 | 0.637 · 0.451 | 0.562 · 0.188 | 0.715 · 0.538 |
| **six-head small ResNet, SGD, UPGrad** | 0.627 [0.609, 0.644] | 0.516 [0.494, 0.543] | 0.697 [0.680, 0.713] | 0.618 · 0.587 | 0.701 · 0.629 | 0.568 · 0.520 | 0.528 · 0.238 | 0.713 · 0.440 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.500 · 0.484 | 0.481 · 0.494 | 0.514 · 0.113 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.520 · 0.521 | 0.561 · 0.539 | 0.526 · 0.108 |
| **six-head small ResNet, SGD, UPGrad** | 0.499 · 0.521 | 0.465 · 0.553 | 0.535 · 0.136 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.714 [0.695, 0.733] | 0.446 [0.424, 0.478] | 0.754 [0.739, 0.769] | 0.695 · 0.510 | 0.799 · 0.649 | 0.657 · 0.448 | 0.621 · 0.204 | 0.762 · 0.450 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.742 [0.726, 0.757] | 0.469 [0.449, 0.499] | 0.766 [0.753, 0.779] | 0.682 · 0.530 | 0.799 · 0.624 | 0.728 · 0.446 | 0.632 · 0.176 | 0.784 · 0.532 |
| **six-head small ResNet, SGD, UPGrad** | 0.677 [0.661, 0.693] | 0.439 [0.420, 0.471] | 0.740 [0.727, 0.754] | 0.742 · 0.582 | 0.629 · 0.407 | 0.598 · 0.516 | 0.618 · 0.224 | 0.782 · 0.436 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.500 · 0.484 | 0.480 · 0.004 | 0.481 · 0.494 | 0.514 · 0.113 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.520 · 0.521 | 0.478 · 0.005 | 0.561 · 0.539 | 0.526 · 0.108 |
| **six-head small ResNet, SGD, UPGrad** | 0.499 · 0.521 | 0.400 · 0.005 | 0.465 · 0.553 | 0.535 · 0.136 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.701 [0.687, 0.713] | 0.855 [0.848, 0.863] | 0.761 [0.750, 0.772] | 0.667 · 0.861 | 0.689 · 0.873 | 0.769 · 0.911 | 0.669 · 0.780 | 0.725 · 0.855 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.702 [0.689, 0.715] | 0.853 [0.846, 0.860] | 0.758 [0.747, 0.770] | 0.665 · 0.862 | 0.674 · 0.853 | 0.761 · 0.903 | 0.683 · 0.785 | 0.731 · 0.874 |
| **six-head small ResNet, SGD, UPGrad** | 0.687 [0.672, 0.701] | 0.843 [0.834, 0.853] | 0.746 [0.734, 0.758] | 0.689 · 0.839 | 0.630 · 0.844 | 0.742 · 0.913 | 0.660 · 0.770 | 0.726 · 0.875 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.499 · 0.563 | 0.539 · 0.971 | 0.531 · 0.424 | 0.507 · 0.716 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.510 · 0.586 | 0.541 · 0.972 | 0.519 · 0.400 | 0.514 · 0.698 |
| **six-head small ResNet, SGD, UPGrad** | 0.499 · 0.558 | 0.597 · 0.953 | 0.516 · 0.370 | 0.494 · 0.701 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.610 [0.595, 0.625] | 0.662 [0.639, 0.687] | 0.657 [0.642, 0.672] | 0.601 · 0.733 | 0.589 · 0.622 | 0.690 · 0.791 | 0.554 · 0.545 | 0.629 · 0.650 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.611 [0.596, 0.626] | 0.654 [0.634, 0.676] | 0.655 [0.639, 0.671] | 0.605 · 0.736 | 0.570 · 0.658 | 0.678 · 0.769 | 0.567 · 0.551 | 0.635 · 0.623 |
| **six-head small ResNet, SGD, UPGrad** | 0.597 [0.580, 0.615] | 0.643 [0.620, 0.670] | 0.632 [0.615, 0.648] | 0.612 · 0.728 | 0.568 · 0.623 | 0.633 · 0.782 | 0.555 · 0.548 | 0.639 · 0.613 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.499 · 0.563 | 0.531 · 0.424 | 0.507 · 0.716 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.510 · 0.586 | 0.519 · 0.400 | 0.514 · 0.698 |
| **six-head small ResNet, SGD, UPGrad** | 0.499 · 0.558 | 0.516 · 0.370 | 0.494 · 0.701 |
