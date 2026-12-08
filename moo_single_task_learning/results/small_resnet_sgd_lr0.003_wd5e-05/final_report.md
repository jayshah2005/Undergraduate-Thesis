# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.003_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA-GN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.911 [0.898, 0.924] | 0.971 [0.964, 0.977] | 0.988 [0.985, 0.990] | 0.695 · 0.763 | 0.990 · 1.000 | 0.995 · 0.999 | 0.935 · 0.961 | 0.940 · 0.994 |
| **six-head small ResNet, SGD, MGDA** | 0.890 [0.876, 0.903] | 0.916 [0.906, 0.926] | 0.957 [0.952, 0.961] | 0.630 · 0.582 | 0.935 · 0.979 | 0.995 · 0.999 | 0.955 · 0.978 | 0.935 · 0.975 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.890 [0.875, 0.905] | 0.958 [0.950, 0.965] | 0.982 [0.978, 0.985] | 0.630 · 0.683 | 0.980 · 1.000 | 0.990 · 0.997 | 0.925 · 0.978 | 0.925 · 0.999 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.886 [0.871, 0.901] | 0.957 [0.946, 0.968] | 0.981 [0.977, 0.986] | 0.640 · 0.721 | 0.940 · 0.997 | 0.985 · 0.996 | 0.950 · 0.967 | 0.915 · 0.993 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.875 [0.858, 0.890] | 0.954 [0.945, 0.961] | 0.980 [0.976, 0.983] | 0.600 · 0.682 | 0.950 · 0.997 | 0.990 · 0.999 | 0.915 · 0.972 | 0.920 · 0.995 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.886 [0.870, 0.902] | 0.938 [0.927, 0.947] | 0.971 [0.966, 0.976] | 0.625 · 0.674 | 0.965 · 0.999 | 0.975 · 0.996 | 0.920 · 0.951 | 0.945 · 0.988 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.896 [0.881, 0.910] | 0.942 [0.934, 0.951] | 0.974 [0.969, 0.978] | 0.625 · 0.680 | 0.965 · 0.998 | 0.970 · 0.996 | 0.975 · 0.989 | 0.945 · 0.994 |
| **six-head small ResNet, SGD, UPGrad** | 0.901 [0.889, 0.913] | 0.954 [0.946, 0.961] | 0.976 [0.973, 0.980] | 0.625 · 0.681 | 0.975 · 0.999 | 0.995 · 1.000 | 0.955 · 0.975 | 0.955 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.630 [0.615, 0.645] | 0.499 [0.475, 0.530] | 0.687 [0.673, 0.699] | 0.658 · 0.551 | 0.701 · 0.627 | 0.522 · 0.523 | 0.482 · 0.222 | 0.708 · 0.457 |
| **six-head small ResNet, SGD, MGDA** | 0.594 [0.571, 0.616] | 0.457 [0.432, 0.486] | 0.644 [0.627, 0.660] | 0.582 · 0.553 | 0.711 · 0.607 | 0.536 · 0.521 | 0.566 · 0.222 | 0.593 · 0.355 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.638 [0.617, 0.659] | 0.466 [0.444, 0.496] | 0.672 [0.657, 0.687] | 0.670 · 0.536 | 0.709 · 0.634 | 0.578 · 0.511 | 0.518 · 0.226 | 0.705 · 0.447 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.621 [0.609, 0.632] | 0.475 [0.452, 0.504] | 0.660 [0.647, 0.671] | 0.663 · 0.563 | 0.701 · 0.636 | 0.500 · 0.598 | 0.578 · 0.198 | 0.694 · 0.470 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.613 [0.588, 0.638] | 0.481 [0.448, 0.520] | 0.657 [0.632, 0.679] | 0.517 · 0.498 | 0.686 · 0.638 | 0.559 · 0.515 | 0.503 · 0.203 | 0.617 · 0.405 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.617 [0.597, 0.636] | 0.458 [0.437, 0.488] | 0.657 [0.638, 0.677] | 0.649 · 0.596 | 0.701 · 0.613 | 0.605 · 0.396 | 0.524 · 0.201 | 0.575 · 0.408 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.629 [0.608, 0.651] | 0.480 [0.459, 0.510] | 0.679 [0.662, 0.695] | 0.686 · 0.552 | 0.705 · 0.619 | 0.596 · 0.501 | 0.541 · 0.192 | 0.568 · 0.404 |
| **six-head small ResNet, SGD, UPGrad** | 0.629 [0.613, 0.646] | 0.494 [0.466, 0.526] | 0.675 [0.657, 0.691] | 0.652 · 0.598 | 0.701 · 0.644 | 0.542 · 0.528 | 0.555 · 0.262 | 0.704 · 0.450 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.506 · 0.477 | 0.501 · 0.546 | 0.491 · 0.113 |
| **six-head small ResNet, SGD, MGDA** | 0.447 · 0.355 | 0.496 · 0.537 | 0.487 · 0.103 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.500 · 0.476 | 0.477 · 0.489 | 0.478 · 0.106 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.509 · 0.443 | 0.466 · 0.526 | 0.521 · 0.126 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.547 · 0.558 | 0.513 · 0.527 | 0.517 · 0.166 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.491 · 0.489 | 0.474 · 0.528 | 0.532 · 0.108 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.476 · 0.561 | 0.517 · 0.507 | 0.461 · 0.089 |
| **six-head small ResNet, SGD, UPGrad** | 0.509 · 0.491 | 0.463 · 0.541 | 0.496 · 0.092 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.683 [0.669, 0.697] | 0.468 [0.442, 0.502] | 0.747 [0.735, 0.759] | 0.753 · 0.544 | 0.791 · 0.614 | 0.547 · 0.517 | 0.539 · 0.208 | 0.718 · 0.401 |
| **six-head small ResNet, SGD, MGDA** | 0.657 [0.636, 0.678] | 0.438 [0.414, 0.470] | 0.724 [0.711, 0.737] | 0.650 · 0.545 | 0.794 · 0.593 | 0.559 · 0.516 | 0.635 · 0.219 | 0.660 · 0.330 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.720 [0.700, 0.739] | 0.459 [0.438, 0.488] | 0.761 [0.751, 0.772] | 0.737 · 0.528 | 0.799 · 0.620 | 0.663 · 0.505 | 0.603 · 0.220 | 0.785 · 0.442 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.681 [0.670, 0.692] | 0.452 [0.428, 0.481] | 0.727 [0.715, 0.737] | 0.762 · 0.555 | 0.791 · 0.622 | 0.500 · 0.594 | 0.659 · 0.196 | 0.727 · 0.460 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.640 [0.616, 0.665] | 0.401 [0.373, 0.441] | 0.690 [0.669, 0.710] | 0.610 · 0.464 | 0.727 · 0.597 | 0.639 · 0.508 | 0.528 · 0.191 | 0.547 · 0.256 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.681 [0.663, 0.698] | 0.389 [0.371, 0.416] | 0.706 [0.692, 0.721] | 0.750 · 0.593 | 0.791 · 0.602 | 0.689 · 0.391 | 0.615 · 0.200 | 0.533 · 0.248 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.684 [0.665, 0.703] | 0.407 [0.390, 0.436] | 0.724 [0.711, 0.736] | 0.777 · 0.548 | 0.790 · 0.609 | 0.681 · 0.495 | 0.618 · 0.191 | 0.513 · 0.264 |
| **six-head small ResNet, SGD, UPGrad** | 0.674 [0.657, 0.689] | 0.436 [0.409, 0.469] | 0.721 [0.705, 0.735] | 0.741 · 0.593 | 0.659 · 0.434 | 0.563 · 0.456 | 0.632 · 0.261 | 0.772 · 0.445 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.506 · 0.477 | 0.450 · 0.004 | 0.501 · 0.546 | 0.491 · 0.113 |
| **six-head small ResNet, SGD, MGDA** | 0.447 · 0.355 | 0.488 · 0.004 | 0.496 · 0.537 | 0.487 · 0.103 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.500 · 0.476 | 0.496 · 0.008 | 0.477 · 0.489 | 0.478 · 0.106 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.509 · 0.443 | 0.462 · 0.005 | 0.466 · 0.526 | 0.521 · 0.126 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.547 · 0.558 | 0.355 · 0.007 | 0.513 · 0.527 | 0.517 · 0.166 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.491 · 0.489 | 0.390 · 0.006 | 0.474 · 0.528 | 0.532 · 0.108 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.476 · 0.561 | 0.398 · 0.008 | 0.517 · 0.507 | 0.461 · 0.089 |
| **six-head small ResNet, SGD, UPGrad** | 0.509 · 0.491 | 0.414 · 0.007 | 0.463 · 0.541 | 0.496 · 0.092 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.696 [0.685, 0.708] | 0.855 [0.848, 0.863] | 0.768 [0.758, 0.777] | 0.668 · 0.867 | 0.684 · 0.878 | 0.762 · 0.907 | 0.667 · 0.789 | 0.714 · 0.883 |
| **six-head small ResNet, SGD, MGDA** | 0.676 [0.663, 0.688] | 0.836 [0.828, 0.844] | 0.746 [0.735, 0.756] | 0.639 · 0.799 | 0.688 · 0.863 | 0.767 · 0.918 | 0.621 · 0.781 | 0.710 · 0.875 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.695 [0.679, 0.711] | 0.853 [0.845, 0.861] | 0.757 [0.745, 0.768] | 0.694 · 0.869 | 0.680 · 0.855 | 0.785 · 0.909 | 0.677 · 0.786 | 0.676 · 0.870 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.676 [0.662, 0.691] | 0.837 [0.830, 0.846] | 0.749 [0.738, 0.760] | 0.659 · 0.867 | 0.691 · 0.854 | 0.687 · 0.874 | 0.665 · 0.763 | 0.697 · 0.875 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.689 [0.674, 0.705] | 0.851 [0.842, 0.861] | 0.762 [0.750, 0.774] | 0.673 · 0.864 | 0.671 · 0.854 | 0.754 · 0.904 | 0.665 · 0.787 | 0.704 · 0.862 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.679 [0.664, 0.694] | 0.857 [0.849, 0.864] | 0.756 [0.746, 0.766] | 0.668 · 0.868 | 0.690 · 0.872 | 0.733 · 0.905 | 0.662 · 0.818 | 0.684 · 0.874 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.684 [0.670, 0.699] | 0.840 [0.831, 0.849] | 0.743 [0.732, 0.755] | 0.682 · 0.869 | 0.686 · 0.847 | 0.785 · 0.910 | 0.662 · 0.795 | 0.647 · 0.809 |
| **six-head small ResNet, SGD, UPGrad** | 0.697 [0.684, 0.709] | 0.851 [0.844, 0.858] | 0.762 [0.753, 0.770] | 0.684 · 0.868 | 0.687 · 0.865 | 0.713 · 0.908 | 0.671 · 0.770 | 0.728 · 0.877 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.483 · 0.551 | 0.496 · 0.954 | 0.511 · 0.423 | 0.507 · 0.711 |
| **six-head small ResNet, SGD, MGDA** | 0.461 · 0.494 | 0.576 · 0.955 | 0.522 · 0.445 | 0.518 · 0.706 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.504 · 0.562 | 0.539 · 0.972 | 0.522 · 0.416 | 0.530 · 0.701 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.471 · 0.520 | 0.549 · 0.941 | 0.519 · 0.438 | 0.514 · 0.704 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.488 · 0.554 | 0.582 · 0.972 | 0.517 · 0.492 | 0.511 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.476 · 0.545 | 0.535 · 0.984 | 0.522 · 0.438 | 0.483 · 0.696 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.489 · 0.548 | 0.629 · 0.967 | 0.525 · 0.421 | 0.519 · 0.715 |
| **six-head small ResNet, SGD, UPGrad** | 0.508 · 0.584 | 0.556 · 0.957 | 0.511 · 0.388 | 0.485 · 0.687 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.600 [0.586, 0.614] | 0.658 [0.641, 0.679] | 0.659 [0.645, 0.673] | 0.588 · 0.719 | 0.578 · 0.662 | 0.663 · 0.807 | 0.562 · 0.571 | 0.627 · 0.644 |
| **six-head small ResNet, SGD, MGDA** | 0.603 [0.589, 0.616] | 0.651 [0.635, 0.672] | 0.650 [0.636, 0.663] | 0.597 · 0.714 | 0.584 · 0.639 | 0.694 · 0.797 | 0.563 · 0.552 | 0.619 · 0.656 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.607 [0.589, 0.626] | 0.650 [0.628, 0.673] | 0.647 [0.631, 0.664] | 0.619 · 0.732 | 0.578 · 0.644 | 0.715 · 0.783 | 0.560 · 0.540 | 0.611 · 0.620 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.589 [0.571, 0.606] | 0.633 [0.613, 0.656] | 0.634 [0.618, 0.650] | 0.584 · 0.706 | 0.578 · 0.653 | 0.628 · 0.690 | 0.532 · 0.527 | 0.653 · 0.621 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.597 [0.579, 0.615] | 0.658 [0.637, 0.683] | 0.665 [0.651, 0.680] | 0.590 · 0.722 | 0.579 · 0.655 | 0.670 · 0.750 | 0.555 · 0.577 | 0.614 · 0.648 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.586 [0.568, 0.603] | 0.647 [0.626, 0.674] | 0.646 [0.632, 0.661] | 0.589 · 0.735 | 0.586 · 0.639 | 0.629 · 0.762 | 0.562 · 0.594 | 0.616 · 0.646 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.605 [0.589, 0.621] | 0.653 [0.633, 0.676] | 0.644 [0.630, 0.659] | 0.604 · 0.733 | 0.585 · 0.642 | 0.715 · 0.789 | 0.562 · 0.606 | 0.616 · 0.605 |
| **six-head small ResNet, SGD, UPGrad** | 0.585 [0.571, 0.600] | 0.644 [0.630, 0.664] | 0.647 [0.634, 0.660] | 0.601 · 0.715 | 0.579 · 0.618 | 0.568 · 0.768 | 0.546 · 0.516 | 0.626 · 0.642 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.483 · 0.551 | 0.511 · 0.423 | 0.507 · 0.711 |
| **six-head small ResNet, SGD, MGDA** | 0.461 · 0.494 | 0.522 · 0.445 | 0.518 · 0.706 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.504 · 0.562 | 0.522 · 0.416 | 0.530 · 0.701 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.471 · 0.520 | 0.519 · 0.438 | 0.514 · 0.704 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.488 · 0.554 | 0.517 · 0.492 | 0.511 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.476 · 0.545 | 0.522 · 0.438 | 0.483 · 0.696 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.489 · 0.548 | 0.525 · 0.421 | 0.519 · 0.715 |
| **six-head small ResNet, SGD, UPGrad** | 0.508 · 0.584 | 0.511 · 0.388 | 0.485 · 0.687 |
