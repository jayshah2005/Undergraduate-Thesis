# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.01`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.899 [0.887, 0.911] | 0.966 [0.961, 0.972] | 0.983 [0.980, 0.987] | 0.615 · 0.716 | 0.985 · 0.995 | 0.990 · 1.000 | 0.965 · 0.994 | 0.940 · 1.000 |
| **six-head small ResNet, SGD, MGDA** | 0.857 [0.840, 0.872] | 0.918 [0.906, 0.929] | 0.958 [0.952, 0.964] | 0.630 · 0.705 | 0.930 · 0.978 | 0.980 · 1.000 | 0.855 · 0.863 | 0.890 · 0.986 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.815 [0.799, 0.831] | 0.863 [0.849, 0.877] | 0.924 [0.917, 0.931] | 0.435 · 0.467 | 0.965 · 0.989 | 0.985 · 0.999 | 0.830 · 0.883 | 0.860 · 0.967 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.899 [0.885, 0.913] | 0.959 [0.948, 0.970] | 0.982 [0.977, 0.986] | 0.640 · 0.729 | 0.930 · 0.992 | 0.990 · 1.000 | 0.950 · 0.977 | 0.985 · 0.999 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.844 [0.830, 0.858] | 0.933 [0.924, 0.941] | 0.970 [0.965, 0.974] | 0.545 · 0.616 | 0.990 · 1.000 | 0.985 · 1.000 | 0.800 · 0.913 | 0.900 · 0.991 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.852 [0.838, 0.866] | 0.919 [0.909, 0.930] | 0.960 [0.954, 0.966] | 0.600 · 0.610 | 0.965 · 0.991 | 0.990 · 0.991 | 0.805 · 0.910 | 0.900 · 0.990 |
| **six-head small ResNet, SGD, UPGrad** | 0.907 [0.895, 0.918] | 0.954 [0.946, 0.962] | 0.978 [0.974, 0.982] | 0.625 · 0.695 | 0.960 · 0.981 | 0.990 · 0.999 | 0.980 · 0.991 | 0.980 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.618 [0.610, 0.626] | 0.484 [0.462, 0.516] | 0.665 [0.650, 0.679] | 0.675 · 0.578 | 0.701 · 0.618 | 0.500 · 0.368 | 0.537 · 0.213 | 0.708 · 0.417 |
| **six-head small ResNet, SGD, MGDA** | 0.637 [0.618, 0.654] | 0.495 [0.472, 0.523] | 0.686 [0.669, 0.702] | 0.631 · 0.480 | 0.701 · 0.635 | 0.489 · 0.520 | 0.584 · 0.223 | 0.674 · 0.449 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.619 [0.597, 0.642] | 0.495 [0.471, 0.526] | 0.667 [0.648, 0.685] | 0.630 · 0.545 | 0.664 · 0.628 | 0.614 · 0.616 | 0.539 · 0.204 | 0.680 · 0.403 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.613 [0.589, 0.636] | 0.504 [0.479, 0.532] | 0.670 [0.651, 0.690] | 0.604 · 0.564 | 0.703 · 0.646 | 0.515 · 0.469 | 0.493 · 0.203 | 0.685 · 0.423 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.615 [0.597, 0.633] | 0.490 [0.470, 0.518] | 0.673 [0.658, 0.686] | 0.612 · 0.561 | 0.709 · 0.594 | 0.513 · 0.422 | 0.525 · 0.182 | 0.706 · 0.377 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.649 [0.627, 0.670] | 0.500 [0.478, 0.529] | 0.687 [0.670, 0.703] | 0.680 · 0.558 | 0.718 · 0.586 | 0.556 · 0.486 | 0.527 · 0.212 | 0.685 · 0.388 |
| **six-head small ResNet, SGD, UPGrad** | 0.640 [0.624, 0.655] | 0.518 [0.494, 0.546] | 0.684 [0.668, 0.699] | 0.682 · 0.592 | 0.701 · 0.631 | 0.521 · 0.508 | 0.506 · 0.229 | 0.691 · 0.462 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.509 · 0.466 | 0.435 · 0.561 | 0.542 · 0.168 |
| **six-head small ResNet, SGD, MGDA** | 0.608 · 0.496 | 0.472 · 0.539 | 0.540 · 0.138 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.454 · 0.457 | 0.504 · 0.559 | 0.547 · 0.143 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.521 · 0.458 | 0.475 · 0.564 | 0.495 · 0.148 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.484 · 0.541 | 0.438 · 0.516 | 0.526 · 0.122 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.555 · 0.517 | 0.461 · 0.535 | 0.513 · 0.155 |
| **six-head small ResNet, SGD, UPGrad** | 0.594 · 0.522 | 0.433 · 0.564 | 0.510 · 0.153 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.661 [0.651, 0.670] | 0.431 [0.409, 0.465] | 0.712 [0.698, 0.726] | 0.778 · 0.574 | 0.673 · 0.532 | 0.500 · 0.290 | 0.630 · 0.208 | 0.743 · 0.394 |
| **six-head small ResNet, SGD, MGDA** | 0.661 [0.642, 0.679] | 0.386 [0.366, 0.415] | 0.702 [0.685, 0.719] | 0.694 · 0.451 | 0.714 · 0.418 | 0.493 · 0.481 | 0.612 · 0.217 | 0.707 · 0.348 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.662 [0.638, 0.685] | 0.461 [0.436, 0.495] | 0.733 [0.718, 0.748] | 0.699 · 0.514 | 0.731 · 0.618 | 0.624 · 0.611 | 0.621 · 0.202 | 0.661 · 0.376 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.646 [0.624, 0.669] | 0.406 [0.383, 0.439] | 0.691 [0.672, 0.710] | 0.663 · 0.527 | 0.661 · 0.461 | 0.545 · 0.452 | 0.557 · 0.186 | 0.737 · 0.381 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.700 [0.682, 0.718] | 0.479 [0.460, 0.505] | 0.759 [0.748, 0.771] | 0.702 · 0.551 | 0.799 · 0.588 | 0.579 · 0.416 | 0.622 · 0.175 | 0.790 · 0.375 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.719 [0.698, 0.739] | 0.490 [0.468, 0.521] | 0.768 [0.754, 0.781] | 0.773 · 0.547 | 0.790 · 0.570 | 0.616 · 0.478 | 0.587 · 0.210 | 0.760 · 0.387 |
| **six-head small ResNet, SGD, UPGrad** | 0.676 [0.660, 0.691] | 0.494 [0.469, 0.521] | 0.751 [0.738, 0.763] | 0.777 · 0.590 | 0.791 · 0.623 | 0.540 · 0.505 | 0.556 · 0.228 | 0.637 · 0.417 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.509 · 0.466 | 0.402 · 0.006 | 0.435 · 0.561 | 0.542 · 0.168 |
| **six-head small ResNet, SGD, MGDA** | 0.608 · 0.496 | 0.414 · 0.006 | 0.472 · 0.539 | 0.540 · 0.138 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.454 · 0.457 | 0.422 · 0.004 | 0.504 · 0.559 | 0.547 · 0.143 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.521 · 0.458 | 0.396 · 0.005 | 0.475 · 0.564 | 0.495 · 0.148 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.484 · 0.541 | 0.478 · 0.011 | 0.438 · 0.516 | 0.526 · 0.122 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.555 · 0.517 | 0.496 · 0.006 | 0.461 · 0.535 | 0.513 · 0.155 |
| **six-head small ResNet, SGD, UPGrad** | 0.594 · 0.522 | 0.416 · 0.005 | 0.433 · 0.564 | 0.510 · 0.153 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.690 [0.677, 0.702] | 0.850 [0.843, 0.856] | 0.746 [0.736, 0.755] | 0.665 · 0.833 | 0.667 · 0.867 | 0.729 · 0.902 | 0.673 · 0.803 | 0.727 · 0.872 |
| **six-head small ResNet, SGD, MGDA** | 0.665 [0.648, 0.682] | 0.826 [0.812, 0.840] | 0.734 [0.718, 0.749] | 0.642 · 0.837 | 0.694 · 0.871 | 0.710 · 0.904 | 0.627 · 0.747 | 0.643 · 0.785 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.661 [0.648, 0.676] | 0.837 [0.830, 0.844] | 0.744 [0.734, 0.753] | 0.566 · 0.801 | 0.677 · 0.865 | 0.686 · 0.907 | 0.667 · 0.784 | 0.699 · 0.852 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.654 [0.638, 0.669] | 0.835 [0.827, 0.844] | 0.731 [0.719, 0.742] | 0.656 · 0.862 | 0.659 · 0.847 | 0.677 · 0.869 | 0.648 · 0.774 | 0.683 · 0.878 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.677 [0.664, 0.689] | 0.846 [0.839, 0.854] | 0.743 [0.733, 0.752] | 0.674 · 0.857 | 0.680 · 0.851 | 0.675 · 0.909 | 0.660 · 0.801 | 0.704 · 0.862 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.710 [0.697, 0.722] | 0.843 [0.834, 0.853] | 0.752 [0.741, 0.764] | 0.679 · 0.861 | 0.677 · 0.860 | 0.784 · 0.908 | 0.675 · 0.797 | 0.740 · 0.871 |
| **six-head small ResNet, SGD, UPGrad** | 0.687 [0.674, 0.700] | 0.858 [0.852, 0.864] | 0.764 [0.755, 0.772] | 0.590 · 0.849 | 0.638 · 0.875 | 0.772 · 0.905 | 0.665 · 0.776 | 0.717 · 0.884 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.486 · 0.542 | 0.496 · 0.971 | 0.508 · 0.390 | 0.490 · 0.699 |
| **six-head small ResNet, SGD, MGDA** | 0.514 · 0.523 | 0.512 · 0.955 | 0.539 · 0.449 | 0.542 · 0.749 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.486 · 0.536 | 0.545 · 0.961 | 0.511 · 0.482 | 0.494 · 0.716 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.481 · 0.517 | 0.537 · 0.949 | 0.510 · 0.358 | 0.441 · 0.680 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.488 · 0.540 | 0.498 · 0.970 | 0.493 · 0.333 | 0.458 · 0.697 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.507 · 0.570 | 0.496 · 0.954 | 0.508 · 0.349 | 0.540 · 0.676 |
| **six-head small ResNet, SGD, UPGrad** | 0.527 · 0.589 | 0.496 · 0.964 | 0.513 · 0.403 | 0.520 · 0.725 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.576 [0.560, 0.592] | 0.638 [0.621, 0.660] | 0.627 [0.613, 0.642] | 0.583 · 0.709 | 0.516 · 0.652 | 0.604 · 0.756 | 0.561 · 0.575 | 0.627 · 0.588 |
| **six-head small ResNet, SGD, MGDA** | 0.608 [0.589, 0.627] | 0.654 [0.631, 0.683] | 0.643 [0.623, 0.662] | 0.574 · 0.698 | 0.627 · 0.643 | 0.690 · 0.791 | 0.504 · 0.524 | 0.646 · 0.600 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.566 [0.551, 0.583] | 0.641 [0.623, 0.663] | 0.644 [0.631, 0.657] | 0.587 · 0.719 | 0.571 · 0.652 | 0.529 · 0.769 | 0.507 · 0.544 | 0.596 · 0.623 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.557 [0.537, 0.576] | 0.616 [0.595, 0.640] | 0.604 [0.588, 0.620] | 0.545 · 0.711 | 0.572 · 0.615 | 0.575 · 0.658 | 0.543 · 0.520 | 0.632 · 0.617 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.557 [0.544, 0.571] | 0.636 [0.617, 0.657] | 0.623 [0.608, 0.638] | 0.592 · 0.744 | 0.571 · 0.630 | 0.510 · 0.766 | 0.510 · 0.547 | 0.613 · 0.575 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.614 [0.599, 0.629] | 0.641 [0.618, 0.666] | 0.642 [0.625, 0.658] | 0.596 · 0.731 | 0.571 · 0.624 | 0.710 · 0.799 | 0.553 · 0.566 | 0.650 · 0.609 |
| **six-head small ResNet, SGD, UPGrad** | 0.619 [0.605, 0.634] | 0.663 [0.649, 0.680] | 0.654 [0.641, 0.666] | 0.561 · 0.720 | 0.596 · 0.673 | 0.691 · 0.804 | 0.539 · 0.553 | 0.636 · 0.636 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.486 · 0.542 | 0.508 · 0.390 | 0.490 · 0.699 |
| **six-head small ResNet, SGD, MGDA** | 0.514 · 0.523 | 0.539 · 0.449 | 0.542 · 0.749 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.486 · 0.536 | 0.511 · 0.482 | 0.494 · 0.716 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.481 · 0.517 | 0.510 · 0.358 | 0.441 · 0.680 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.488 · 0.540 | 0.493 · 0.333 | 0.458 · 0.697 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.507 · 0.570 | 0.508 · 0.349 | 0.540 · 0.676 |
| **six-head small ResNet, SGD, UPGrad** | 0.527 · 0.589 | 0.513 · 0.403 | 0.520 · 0.725 |
