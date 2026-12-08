# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on folds 1, 5; seeds 0–4 on folds 2, 3, 4
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.921 [0.911, 0.931] | 0.982 [0.977, 0.986] | 0.992 [0.990, 0.994] | 0.660 · 0.817 | 0.990 · 0.998 | 0.985 · 0.999 | 0.980 · 0.997 | 0.990 · 1.000 |
| **six-head small ResNet, SGD, MGDA** | 0.866 [0.849, 0.882] | 0.891 [0.876, 0.906] | 0.944 [0.937, 0.950] | 0.615 · 0.619 | 0.920 · 0.958 | 0.980 · 0.997 | 0.895 · 0.920 | 0.920 · 0.988 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.872 [0.858, 0.886] | 0.911 [0.901, 0.921] | 0.955 [0.950, 0.960] | 0.650 · 0.602 | 0.965 · 0.998 | 0.990 · 1.000 | 0.975 · 0.995 | 0.780 · 0.922 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.847 [0.833, 0.862] | 0.921 [0.908, 0.933] | 0.954 [0.947, 0.960] | 0.450 · 0.612 | 0.905 · 0.982 | 0.990 · 0.995 | 0.970 · 0.983 | 0.920 · 0.991 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.849 [0.832, 0.864] | 0.935 [0.926, 0.944] | 0.970 [0.965, 0.974] | 0.490 · 0.576 | 0.950 · 0.989 | 0.985 · 0.998 | 0.935 · 0.965 | 0.885 · 0.996 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.839 [0.822, 0.856] | 0.898 [0.887, 0.909] | 0.943 [0.936, 0.950] | 0.605 · 0.615 | 0.870 · 0.981 | 0.975 · 1.000 | 0.955 · 0.989 | 0.790 · 0.911 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.838 [0.822, 0.855] | 0.894 [0.882, 0.906] | 0.942 [0.935, 0.949] | 0.655 · 0.611 | 0.895 · 0.972 | 0.995 · 0.997 | 0.820 · 0.958 | 0.825 · 0.913 |
| **six-head small ResNet, SGD, UPGrad** | 0.876 [0.862, 0.890] | 0.957 [0.950, 0.963] | 0.980 [0.977, 0.983] | 0.510 · 0.636 | 0.985 · 0.991 | 0.990 · 1.000 | 0.965 · 0.994 | 0.930 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.601 [0.584, 0.617] | 0.487 [0.465, 0.519] | 0.659 [0.646, 0.674] | 0.595 · 0.597 | 0.701 · 0.589 | 0.460 · 0.388 | 0.543 · 0.183 | 0.691 · 0.479 |
| **six-head small ResNet, SGD, MGDA** | 0.612 [0.592, 0.632] | 0.427 [0.407, 0.458] | 0.637 [0.618, 0.655] | 0.499 · 0.348 | 0.701 · 0.644 | 0.498 · 0.423 | 0.550 · 0.227 | 0.658 · 0.421 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.615 [0.601, 0.630] | 0.486 [0.470, 0.509] | 0.678 [0.668, 0.687] | 0.684 · 0.601 | 0.709 · 0.605 | 0.470 · 0.424 | 0.481 · 0.176 | 0.679 · 0.471 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.687 [0.675, 0.699] | 0.513 [0.495, 0.536] | 0.721 [0.707, 0.735] | 0.663 · 0.570 | 0.701 · 0.641 | 0.709 · 0.584 | 0.513 · 0.203 | 0.704 · 0.403 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.594 [0.574, 0.613] | 0.451 [0.434, 0.480] | 0.650 [0.635, 0.665] | 0.603 · 0.539 | 0.715 · 0.666 | 0.566 · 0.566 | 0.540 · 0.224 | 0.575 · 0.410 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.597 [0.579, 0.614] | 0.481 [0.456, 0.512] | 0.656 [0.637, 0.672] | 0.506 · 0.496 | 0.699 · 0.637 | 0.521 · 0.400 | 0.515 · 0.223 | 0.680 · 0.460 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.604 [0.587, 0.621] | 0.497 [0.481, 0.520] | 0.665 [0.651, 0.679] | 0.623 · 0.630 | 0.717 · 0.629 | 0.451 · 0.393 | 0.520 · 0.176 | 0.709 · 0.468 |
| **six-head small ResNet, SGD, UPGrad** | 0.607 [0.591, 0.622] | 0.499 [0.478, 0.526] | 0.667 [0.654, 0.679] | 0.663 · 0.532 | 0.681 · 0.624 | 0.523 · 0.501 | 0.533 · 0.213 | 0.667 · 0.410 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.498 · 0.488 | 0.466 · 0.540 | 0.502 · 0.107 |
| **six-head small ResNet, SGD, MGDA** | 0.612 · 0.527 | 0.519 · 0.511 | 0.519 · 0.120 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.516 · 0.565 | 0.439 · 0.502 | 0.496 · 0.123 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.506 · 0.464 | 0.607 · 0.566 | 0.506 · 0.153 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.481 · 0.398 | 0.448 · 0.494 | 0.508 · 0.124 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.514 · 0.574 | 0.442 · 0.544 | 0.545 · 0.112 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.483 · 0.557 | 0.428 · 0.536 | 0.505 · 0.140 |
| **six-head small ResNet, SGD, UPGrad** | 0.492 · 0.496 | 0.423 · 0.557 | 0.495 · 0.101 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.665 [0.650, 0.680] | 0.408 [0.390, 0.435] | 0.721 [0.707, 0.735] | 0.724 · 0.581 | 0.791 · 0.585 | 0.417 · 0.290 | 0.624 · 0.174 | 0.762 · 0.472 |
| **six-head small ResNet, SGD, MGDA** | 0.656 [0.636, 0.675] | 0.378 [0.360, 0.407] | 0.707 [0.688, 0.724] | 0.624 · 0.322 | 0.791 · 0.635 | 0.510 · 0.421 | 0.523 · 0.161 | 0.717 · 0.406 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.683 [0.670, 0.696] | 0.470 [0.454, 0.493] | 0.748 [0.739, 0.757] | 0.765 · 0.596 | 0.799 · 0.593 | 0.493 · 0.422 | 0.549 · 0.164 | 0.757 · 0.461 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.739 [0.727, 0.751] | 0.466 [0.445, 0.490] | 0.771 [0.757, 0.785] | 0.751 · 0.559 | 0.791 · 0.631 | 0.669 · 0.324 | 0.556 · 0.201 | 0.791 · 0.402 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.601 [0.583, 0.619] | 0.314 [0.305, 0.329] | 0.645 [0.630, 0.660] | 0.660 · 0.523 | 0.641 · 0.308 | 0.446 · 0.268 | 0.627 · 0.214 | 0.628 · 0.394 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.670 [0.652, 0.687] | 0.459 [0.433, 0.490] | 0.727 [0.712, 0.742] | 0.603 · 0.467 | 0.787 · 0.629 | 0.573 · 0.397 | 0.594 · 0.210 | 0.741 · 0.447 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.681 [0.664, 0.697] | 0.483 [0.467, 0.506] | 0.740 [0.728, 0.752] | 0.715 · 0.622 | 0.795 · 0.620 | 0.501 · 0.385 | 0.613 · 0.162 | 0.778 · 0.462 |
| **six-head small ResNet, SGD, UPGrad** | 0.687 [0.672, 0.701] | 0.476 [0.454, 0.507] | 0.754 [0.743, 0.764] | 0.751 · 0.492 | 0.758 · 0.620 | 0.571 · 0.493 | 0.627 · 0.212 | 0.749 · 0.407 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.498 · 0.488 | 0.458 · 0.010 | 0.466 · 0.540 | 0.502 · 0.107 |
| **six-head small ResNet, SGD, MGDA** | 0.612 · 0.527 | 0.438 · 0.004 | 0.519 · 0.511 | 0.519 · 0.120 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.516 · 0.565 | 0.490 · 0.004 | 0.439 · 0.502 | 0.496 · 0.123 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.506 · 0.464 | 0.924 · 0.033 | 0.607 · 0.566 | 0.506 · 0.153 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.481 · 0.398 | 0.829 · 0.017 | 0.448 · 0.494 | 0.508 · 0.124 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.514 · 0.574 | 0.452 · 0.004 | 0.442 · 0.544 | 0.545 · 0.112 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.483 · 0.557 | 0.474 · 0.004 | 0.428 · 0.536 | 0.505 · 0.140 |
| **six-head small ResNet, SGD, UPGrad** | 0.492 · 0.496 | 0.486 · 0.009 | 0.423 · 0.557 | 0.495 · 0.101 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.684 [0.669, 0.699] | 0.850 [0.840, 0.858] | 0.757 [0.744, 0.768] | 0.582 · 0.870 | 0.687 · 0.867 | 0.746 · 0.904 | 0.673 · 0.784 | 0.680 · 0.845 |
| **six-head small ResNet, SGD, MGDA** | 0.685 [0.670, 0.700] | 0.819 [0.808, 0.833] | 0.732 [0.718, 0.745] | 0.610 · 0.792 | 0.666 · 0.848 | 0.757 · 0.896 | 0.669 · 0.757 | 0.693 · 0.826 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.685 [0.674, 0.696] | 0.847 [0.840, 0.854] | 0.743 [0.733, 0.753] | 0.674 · 0.822 | 0.677 · 0.867 | 0.682 · 0.877 | 0.675 · 0.810 | 0.718 · 0.869 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.668 [0.653, 0.683] | 0.835 [0.824, 0.845] | 0.732 [0.718, 0.745] | 0.636 · 0.854 | 0.698 · 0.857 | 0.678 · 0.858 | 0.683 · 0.796 | 0.696 · 0.855 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.676 [0.662, 0.691] | 0.826 [0.812, 0.840] | 0.742 [0.730, 0.754] | 0.677 · 0.832 | 0.684 · 0.852 | 0.753 · 0.912 | 0.667 · 0.775 | 0.614 · 0.738 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.706 [0.689, 0.722] | 0.852 [0.845, 0.860] | 0.759 [0.748, 0.769] | 0.684 · 0.829 | 0.682 · 0.862 | 0.756 · 0.907 | 0.688 · 0.794 | 0.698 · 0.834 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.685 [0.672, 0.698] | 0.849 [0.842, 0.857] | 0.748 [0.737, 0.760] | 0.686 · 0.845 | 0.677 · 0.867 | 0.698 · 0.896 | 0.648 · 0.801 | 0.715 · 0.868 |
| **six-head small ResNet, SGD, UPGrad** | 0.697 [0.685, 0.711] | 0.851 [0.844, 0.858] | 0.762 [0.752, 0.771] | 0.674 · 0.856 | 0.680 · 0.874 | 0.731 · 0.912 | 0.665 · 0.783 | 0.734 · 0.890 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.511 · 0.580 | 0.543 · 0.966 | 0.548 · 0.439 | 0.507 · 0.740 |
| **six-head small ResNet, SGD, MGDA** | 0.505 · 0.528 | 0.547 · 0.942 | 0.522 · 0.405 | 0.506 · 0.727 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.489 · 0.547 | 0.498 · 0.976 | 0.505 · 0.352 | 0.493 · 0.699 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.511 · 0.571 | 0.522 · 0.960 | 0.522 · 0.461 | 0.465 · 0.673 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.474 · 0.528 | 0.510 · 0.959 | 0.511 · 0.411 | 0.509 · 0.750 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.533 · 0.567 | 0.494 · 0.972 | 0.529 · 0.416 | 0.551 · 0.721 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.500 · 0.573 | 0.490 · 0.971 | 0.516 · 0.389 | 0.479 · 0.691 |
| **six-head small ResNet, SGD, UPGrad** | 0.482 · 0.566 | 0.483 · 0.952 | 0.511 · 0.387 | 0.550 · 0.713 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.606 [0.588, 0.625] | 0.657 [0.633, 0.686] | 0.654 [0.638, 0.670] | 0.566 · 0.714 | 0.571 · 0.663 | 0.646 · 0.784 | 0.568 · 0.550 | 0.604 · 0.625 |
| **six-head small ResNet, SGD, MGDA** | 0.606 [0.589, 0.625] | 0.648 [0.625, 0.673] | 0.629 [0.612, 0.647] | 0.584 · 0.687 | 0.530 · 0.618 | 0.691 · 0.756 | 0.554 · 0.526 | 0.624 · 0.656 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.564 [0.550, 0.577] | 0.634 [0.617, 0.656] | 0.624 [0.609, 0.638] | 0.592 · 0.732 | 0.571 · 0.641 | 0.523 · 0.687 | 0.508 · 0.570 | 0.624 · 0.627 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.569 [0.551, 0.588] | 0.619 [0.595, 0.649] | 0.612 [0.593, 0.630] | 0.556 · 0.704 | 0.616 · 0.660 | 0.511 · 0.631 | 0.588 · 0.621 | 0.655 · 0.541 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.597 [0.581, 0.613] | 0.655 [0.634, 0.680] | 0.652 [0.639, 0.666] | 0.602 · 0.732 | 0.584 · 0.655 | 0.671 · 0.800 | 0.547 · 0.527 | 0.607 · 0.581 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.615 [0.595, 0.636] | 0.658 [0.642, 0.678] | 0.651 [0.634, 0.667] | 0.631 · 0.711 | 0.587 · 0.632 | 0.661 · 0.786 | 0.543 · 0.567 | 0.622 · 0.653 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.574 [0.557, 0.590] | 0.637 [0.617, 0.661] | 0.631 [0.614, 0.649] | 0.614 · 0.738 | 0.571 · 0.613 | 0.548 · 0.748 | 0.517 · 0.581 | 0.615 · 0.594 |
| **six-head small ResNet, SGD, UPGrad** | 0.593 [0.576, 0.610] | 0.659 [0.637, 0.682] | 0.655 [0.641, 0.668] | 0.592 · 0.737 | 0.571 · 0.629 | 0.613 · 0.793 | 0.543 · 0.562 | 0.644 · 0.681 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.511 · 0.580 | 0.548 · 0.439 | 0.507 · 0.740 |
| **six-head small ResNet, SGD, MGDA** | 0.505 · 0.528 | 0.522 · 0.405 | 0.506 · 0.727 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.489 · 0.547 | 0.505 · 0.352 | 0.493 · 0.699 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.511 · 0.571 | 0.522 · 0.461 | 0.465 · 0.673 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.474 · 0.528 | 0.511 · 0.411 | 0.509 · 0.750 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.533 · 0.567 | 0.529 · 0.416 | 0.551 · 0.721 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.500 · 0.573 | 0.516 · 0.389 | 0.479 · 0.691 |
| **six-head small ResNet, SGD, UPGrad** | 0.482 · 0.566 | 0.511 · 0.387 | 0.550 · 0.713 |
