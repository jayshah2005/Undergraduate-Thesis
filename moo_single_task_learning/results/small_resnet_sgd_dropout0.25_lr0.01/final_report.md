# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01`.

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
| **six-head small ResNet, SGD, SVD-PGA** | 0.799 [0.781, 0.818] | 0.890 [0.879, 0.902] | 0.938 [0.931, 0.945] | 0.605 · 0.615 | 0.870 · 0.981 | 0.975 · 1.000 | 0.755 · 0.940 | 0.790 · 0.911 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.838 [0.822, 0.855] | 0.894 [0.882, 0.906] | 0.942 [0.935, 0.949] | 0.655 · 0.611 | 0.895 · 0.972 | 0.995 · 0.997 | 0.820 · 0.958 | 0.825 · 0.913 |
| **six-head small ResNet, SGD, UPGrad** | 0.876 [0.862, 0.890] | 0.957 [0.950, 0.963] | 0.980 [0.977, 0.983] | 0.510 · 0.636 | 0.985 · 0.991 | 0.990 · 1.000 | 0.965 · 0.994 | 0.930 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.595 [0.580, 0.610] | 0.469 [0.445, 0.501] | 0.639 [0.620, 0.657] | 0.506 · 0.496 | 0.699 · 0.637 | 0.521 · 0.400 | 0.546 · 0.233 | 0.680 · 0.460 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.604 [0.587, 0.621] | 0.497 [0.481, 0.520] | 0.665 [0.651, 0.679] | 0.623 · 0.630 | 0.717 · 0.629 | 0.451 · 0.393 | 0.520 · 0.176 | 0.709 · 0.468 |
| **six-head small ResNet, SGD, UPGrad** | 0.607 [0.591, 0.622] | 0.499 [0.478, 0.526] | 0.667 [0.654, 0.679] | 0.663 · 0.532 | 0.681 · 0.624 | 0.523 · 0.501 | 0.533 · 0.213 | 0.667 · 0.410 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.507 · 0.537 | 0.430 · 0.543 | 0.545 · 0.113 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.483 · 0.557 | 0.428 · 0.536 | 0.505 · 0.140 |
| **six-head small ResNet, SGD, UPGrad** | 0.492 · 0.496 | 0.423 · 0.557 | 0.495 · 0.101 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.671 [0.654, 0.686] | 0.450 [0.424, 0.481] | 0.722 [0.706, 0.737] | 0.603 · 0.467 | 0.787 · 0.629 | 0.573 · 0.397 | 0.636 · 0.231 | 0.741 · 0.447 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.681 [0.664, 0.697] | 0.483 [0.467, 0.506] | 0.740 [0.728, 0.752] | 0.715 · 0.622 | 0.795 · 0.620 | 0.501 · 0.385 | 0.613 · 0.162 | 0.778 · 0.462 |
| **six-head small ResNet, SGD, UPGrad** | 0.687 [0.672, 0.701] | 0.476 [0.454, 0.507] | 0.754 [0.743, 0.764] | 0.751 · 0.492 | 0.758 · 0.620 | 0.571 · 0.493 | 0.627 · 0.212 | 0.749 · 0.407 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.507 · 0.537 | 0.452 · 0.005 | 0.430 · 0.543 | 0.545 · 0.113 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.483 · 0.557 | 0.474 · 0.004 | 0.428 · 0.536 | 0.505 · 0.140 |
| **six-head small ResNet, SGD, UPGrad** | 0.492 · 0.496 | 0.486 · 0.009 | 0.423 · 0.557 | 0.495 · 0.101 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.706 [0.689, 0.722] | 0.853 [0.845, 0.861] | 0.757 [0.747, 0.768] | 0.684 · 0.829 | 0.682 · 0.862 | 0.756 · 0.907 | 0.688 · 0.813 | 0.698 · 0.834 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.685 [0.672, 0.698] | 0.849 [0.842, 0.857] | 0.748 [0.737, 0.760] | 0.686 · 0.845 | 0.677 · 0.867 | 0.698 · 0.896 | 0.648 · 0.801 | 0.715 · 0.868 |
| **six-head small ResNet, SGD, UPGrad** | 0.697 [0.685, 0.711] | 0.851 [0.844, 0.858] | 0.762 [0.752, 0.771] | 0.674 · 0.856 | 0.680 · 0.874 | 0.731 · 0.912 | 0.665 · 0.783 | 0.734 · 0.890 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.533 · 0.567 | 0.496 · 0.977 | 0.529 · 0.411 | 0.548 · 0.721 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.500 · 0.573 | 0.490 · 0.971 | 0.516 · 0.389 | 0.479 · 0.691 |
| **six-head small ResNet, SGD, UPGrad** | 0.482 · 0.566 | 0.483 · 0.952 | 0.511 · 0.387 | 0.550 · 0.713 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.614 [0.594, 0.635] | 0.658 [0.643, 0.678] | 0.649 [0.634, 0.665] | 0.631 · 0.711 | 0.587 · 0.632 | 0.661 · 0.786 | 0.536 · 0.571 | 0.622 · 0.653 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.574 [0.557, 0.590] | 0.637 [0.617, 0.661] | 0.631 [0.614, 0.649] | 0.614 · 0.738 | 0.571 · 0.613 | 0.548 · 0.748 | 0.517 · 0.581 | 0.615 · 0.594 |
| **six-head small ResNet, SGD, UPGrad** | 0.593 [0.576, 0.610] | 0.659 [0.637, 0.682] | 0.655 [0.641, 0.668] | 0.592 · 0.737 | 0.571 · 0.629 | 0.613 · 0.793 | 0.543 · 0.562 | 0.644 · 0.681 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.533 · 0.567 | 0.529 · 0.411 | 0.548 · 0.721 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.500 · 0.573 | 0.516 · 0.389 | 0.479 · 0.691 |
| **six-head small ResNet, SGD, UPGrad** | 0.482 · 0.566 | 0.511 · 0.387 | 0.550 · 0.713 |
