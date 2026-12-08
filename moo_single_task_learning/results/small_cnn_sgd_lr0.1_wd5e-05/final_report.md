# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.1_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.446 [0.431, 0.462] | 0.547 [0.535, 0.563] | 0.752 [0.741, 0.764] | 0.405 · 0.557 | 0.475 · 0.486 | 0.474 · 0.534 | 0.390 · 0.558 | 0.485 · 0.805 |
| **six-head CNN, SGD, MGDA** | 0.829 [0.811, 0.846] | 0.865 [0.847, 0.882] | 0.942 [0.933, 0.951] | 0.595 · 0.649 | 0.875 · 0.895 | 0.955 · 0.986 | 0.895 · 0.939 | 0.825 · 0.950 |
| **six-head CNN, SGD, MGDA-GN** | 0.800 [0.784, 0.815] | 0.885 [0.872, 0.898] | 0.944 [0.937, 0.951] | 0.500 · 0.705 | 0.940 · 0.950 | 0.985 · 0.998 | 0.830 · 0.892 | 0.745 · 0.909 |
| **six-head CNN, SGD, MGDA-LN** | 0.848 [0.832, 0.863] | 0.901 [0.886, 0.915] | 0.942 [0.934, 0.950] | 0.570 · 0.711 | 0.950 · 0.970 | 0.975 · 0.989 | 0.830 · 0.920 | 0.915 · 0.970 |
| **six-head CNN, SGD, MGDA-LGN** | 0.806 [0.789, 0.822] | 0.874 [0.854, 0.894] | 0.938 [0.929, 0.947] | 0.570 · 0.639 | 0.945 · 0.990 | 0.970 · 0.952 | 0.855 · 0.952 | 0.690 · 0.788 |
| **six-head CNN, SGD, SVD-PGA** | 0.763 [0.748, 0.777] | 0.829 [0.813, 0.847] | 0.918 [0.909, 0.926] | 0.600 · 0.695 | 0.965 · 0.969 | 0.975 · 0.989 | 0.765 · 0.929 | 0.510 · 0.615 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.818 [0.803, 0.834] | 0.883 [0.869, 0.898] | 0.943 [0.935, 0.951] | 0.550 · 0.507 | 0.945 · 0.959 | 0.990 · 0.995 | 0.795 · 0.915 | 0.810 · 0.958 |
| **six-head CNN, SGD, UPGrad** | 0.866 [0.852, 0.880] | 0.927 [0.912, 0.943] | 0.969 [0.964, 0.974] | 0.575 · 0.697 | 0.910 · 0.981 | 0.985 · 0.999 | 0.960 · 0.971 | 0.900 · 0.968 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.552 [0.546, 0.558] | 0.434 [0.413, 0.457] | 0.564 [0.553, 0.574] | 0.501 · 0.438 | 0.500 · 0.596 | 0.500 · 0.462 | 0.500 · 0.302 | 0.505 · 0.255 |
| **six-head CNN, SGD, MGDA** | 0.578 [0.562, 0.595] | 0.470 [0.451, 0.495] | 0.647 [0.633, 0.661] | 0.500 · 0.426 | 0.701 · 0.619 | 0.542 · 0.530 | 0.585 · 0.240 | 0.687 · 0.394 |
| **six-head CNN, SGD, MGDA-GN** | 0.611 [0.596, 0.627] | 0.481 [0.462, 0.507] | 0.673 [0.658, 0.687] | 0.619 · 0.552 | 0.701 · 0.628 | 0.500 · 0.490 | 0.525 · 0.212 | 0.679 · 0.475 |
| **six-head CNN, SGD, MGDA-LN** | 0.629 [0.611, 0.646] | 0.474 [0.454, 0.500] | 0.667 [0.652, 0.682] | 0.668 · 0.579 | 0.701 · 0.515 | 0.517 · 0.488 | 0.549 · 0.293 | 0.676 · 0.466 |
| **six-head CNN, SGD, MGDA-LGN** | 0.658 [0.640, 0.676] | 0.469 [0.451, 0.493] | 0.681 [0.664, 0.696] | 0.673 · 0.516 | 0.695 · 0.656 | 0.601 · 0.531 | 0.520 · 0.237 | 0.692 · 0.400 |
| **six-head CNN, SGD, SVD-PGA** | 0.619 [0.603, 0.634] | 0.499 [0.481, 0.520] | 0.674 [0.660, 0.688] | 0.615 · 0.586 | 0.701 · 0.634 | 0.500 · 0.409 | 0.523 · 0.234 | 0.656 · 0.449 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.617 [0.600, 0.634] | 0.487 [0.460, 0.517] | 0.661 [0.643, 0.678] | 0.630 · 0.536 | 0.709 · 0.653 | 0.459 · 0.397 | 0.519 · 0.256 | 0.685 · 0.362 |
| **six-head CNN, SGD, UPGrad** | 0.605 [0.596, 0.614] | 0.468 [0.450, 0.494] | 0.684 [0.671, 0.696] | 0.663 · 0.589 | 0.672 · 0.549 | 0.500 · 0.586 | 0.529 · 0.251 | 0.695 · 0.402 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.595 · 0.496 | 0.550 · 0.556 | 0.492 · 0.108 |
| **six-head CNN, SGD, MGDA** | 0.508 · 0.415 | 0.416 · 0.533 | 0.500 · 0.135 |
| **six-head CNN, SGD, MGDA-GN** | 0.540 · 0.535 | 0.439 · 0.512 | 0.566 · 0.136 |
| **six-head CNN, SGD, MGDA-LN** | 0.562 · 0.496 | 0.426 · 0.515 | 0.504 · 0.113 |
| **six-head CNN, SGD, MGDA-LGN** | 0.620 · 0.550 | 0.458 · 0.462 | 0.512 · 0.144 |
| **six-head CNN, SGD, SVD-PGA** | 0.609 · 0.504 | 0.422 · 0.562 | 0.526 · 0.137 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.577 · 0.441 | 0.423 · 0.572 | 0.501 · 0.103 |
| **six-head CNN, SGD, UPGrad** | 0.507 · 0.459 | 0.427 · 0.538 | 0.478 · 0.114 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.542 [0.534, 0.550] | 0.324 [0.302, 0.352] | 0.561 [0.547, 0.573] | 0.521 · 0.361 | 0.500 · 0.505 | 0.500 · 0.441 | 0.471 · 0.125 | 0.506 · 0.201 |
| **six-head CNN, SGD, MGDA** | 0.632 [0.616, 0.647] | 0.454 [0.433, 0.479] | 0.732 [0.720, 0.745] | 0.500 · 0.401 | 0.791 · 0.616 | 0.563 · 0.526 | 0.659 · 0.236 | 0.755 · 0.378 |
| **six-head CNN, SGD, MGDA-GN** | 0.678 [0.665, 0.692] | 0.467 [0.448, 0.493] | 0.751 [0.738, 0.764] | 0.726 · 0.541 | 0.791 · 0.615 | 0.500 · 0.455 | 0.606 · 0.201 | 0.742 · 0.472 |
| **six-head CNN, SGD, MGDA-LN** | 0.699 [0.682, 0.714] | 0.457 [0.436, 0.484] | 0.743 [0.731, 0.755] | 0.756 · 0.563 | 0.787 · 0.512 | 0.567 · 0.484 | 0.612 · 0.237 | 0.744 · 0.465 |
| **six-head CNN, SGD, MGDA-LGN** | 0.675 [0.658, 0.692] | 0.380 [0.364, 0.404] | 0.698 [0.683, 0.712] | 0.595 · 0.455 | 0.750 · 0.620 | 0.627 · 0.509 | 0.534 · 0.185 | 0.762 · 0.391 |
| **six-head CNN, SGD, SVD-PGA** | 0.664 [0.648, 0.679] | 0.477 [0.458, 0.499] | 0.745 [0.734, 0.756] | 0.648 · 0.525 | 0.791 · 0.629 | 0.500 · 0.404 | 0.568 · 0.229 | 0.723 · 0.445 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.675 [0.659, 0.691] | 0.469 [0.442, 0.500] | 0.737 [0.723, 0.751] | 0.735 · 0.526 | 0.786 · 0.644 | 0.503 · 0.395 | 0.519 · 0.222 | 0.769 · 0.360 |
| **six-head CNN, SGD, UPGrad** | 0.644 [0.635, 0.654] | 0.385 [0.371, 0.405] | 0.716 [0.704, 0.727] | 0.718 · 0.580 | 0.618 · 0.326 | 0.500 · 0.581 | 0.625 · 0.238 | 0.775 · 0.396 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.595 · 0.496 | 0.195 · 0.005 | 0.550 · 0.556 | 0.492 · 0.108 |
| **six-head CNN, SGD, MGDA** | 0.508 · 0.415 | 0.498 · 0.006 | 0.416 · 0.533 | 0.500 · 0.135 |
| **six-head CNN, SGD, MGDA-GN** | 0.540 · 0.535 | 0.482 · 0.011 | 0.439 · 0.512 | 0.566 · 0.136 |
| **six-head CNN, SGD, MGDA-LN** | 0.562 · 0.496 | 0.486 · 0.005 | 0.426 · 0.515 | 0.504 · 0.113 |
| **six-head CNN, SGD, MGDA-LGN** | 0.620 · 0.550 | 0.353 · 0.011 | 0.458 · 0.462 | 0.512 · 0.144 |
| **six-head CNN, SGD, SVD-PGA** | 0.609 · 0.504 | 0.454 · 0.009 | 0.422 · 0.562 | 0.526 · 0.137 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.577 · 0.441 | 0.458 · 0.005 | 0.423 · 0.572 | 0.501 · 0.103 |
| **six-head CNN, SGD, UPGrad** | 0.507 · 0.459 | 0.388 · 0.005 | 0.427 · 0.538 | 0.478 · 0.114 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.524 [0.512, 0.536] | 0.737 [0.724, 0.750] | 0.601 [0.588, 0.613] | 0.524 · 0.779 | 0.500 · 0.723 | 0.547 · 0.795 | 0.637 · 0.738 | 0.500 · 0.823 |
| **six-head CNN, SGD, MGDA** | 0.688 [0.675, 0.701] | 0.844 [0.835, 0.853] | 0.748 [0.736, 0.760] | 0.621 · 0.853 | 0.630 · 0.867 | 0.772 · 0.895 | 0.685 · 0.779 | 0.686 · 0.854 |
| **six-head CNN, SGD, MGDA-GN** | 0.662 [0.646, 0.678] | 0.823 [0.814, 0.832] | 0.724 [0.710, 0.738] | 0.619 · 0.799 | 0.688 · 0.860 | 0.677 · 0.916 | 0.660 · 0.757 | 0.680 · 0.855 |
| **six-head CNN, SGD, MGDA-LN** | 0.658 [0.642, 0.674] | 0.826 [0.817, 0.835] | 0.730 [0.718, 0.740] | 0.610 · 0.810 | 0.684 · 0.866 | 0.646 · 0.859 | 0.623 · 0.769 | 0.678 · 0.855 |
| **six-head CNN, SGD, MGDA-LGN** | 0.668 [0.653, 0.683] | 0.832 [0.822, 0.843] | 0.736 [0.722, 0.750] | 0.560 · 0.811 | 0.578 · 0.825 | 0.780 · 0.905 | 0.660 · 0.764 | 0.700 · 0.867 |
| **six-head CNN, SGD, SVD-PGA** | 0.667 [0.654, 0.679] | 0.828 [0.817, 0.840] | 0.741 [0.732, 0.750] | 0.672 · 0.813 | 0.684 · 0.854 | 0.664 · 0.897 | 0.660 · 0.799 | 0.662 · 0.839 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.664 [0.649, 0.680] | 0.833 [0.824, 0.842] | 0.732 [0.721, 0.744] | 0.566 · 0.847 | 0.643 · 0.845 | 0.673 · 0.911 | 0.652 · 0.788 | 0.727 · 0.874 |
| **six-head CNN, SGD, UPGrad** | 0.683 [0.669, 0.698] | 0.845 [0.837, 0.852] | 0.744 [0.733, 0.754] | 0.666 · 0.839 | 0.677 · 0.857 | 0.719 · 0.912 | 0.644 · 0.777 | 0.708 · 0.861 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.481 · 0.532 | 0.514 · 0.952 | 0.433 · 0.339 | 0.481 · 0.671 |
| **six-head CNN, SGD, MGDA** | 0.515 · 0.542 | 0.549 · 0.969 | 0.564 · 0.491 | 0.530 · 0.710 |
| **six-head CNN, SGD, MGDA-GN** | 0.485 · 0.524 | 0.488 · 0.947 | 0.533 · 0.415 | 0.478 · 0.648 |
| **six-head CNN, SGD, MGDA-LN** | 0.529 · 0.552 | 0.524 · 0.953 | 0.493 · 0.330 | 0.476 · 0.712 |
| **six-head CNN, SGD, MGDA-LGN** | 0.497 · 0.529 | 0.520 · 0.946 | 0.515 · 0.406 | 0.541 · 0.713 |
| **six-head CNN, SGD, SVD-PGA** | 0.469 · 0.536 | 0.479 · 0.960 | 0.520 · 0.464 | 0.468 · 0.689 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.524 · 0.576 | 0.518 · 0.952 | 0.532 · 0.406 | 0.456 · 0.674 |
| **six-head CNN, SGD, UPGrad** | 0.474 · 0.551 | 0.531 · 0.971 | 0.536 · 0.427 | 0.513 · 0.691 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.482 [0.469, 0.495] | 0.554 [0.536, 0.579] | 0.528 [0.515, 0.540] | 0.521 · 0.654 | 0.500 · 0.603 | 0.500 · 0.562 | 0.494 · 0.455 | 0.500 · 0.578 |
| **six-head CNN, SGD, MGDA** | 0.629 [0.613, 0.645] | 0.651 [0.631, 0.674] | 0.646 [0.630, 0.662] | 0.603 · 0.724 | 0.595 · 0.688 | 0.691 · 0.748 | 0.567 · 0.543 | 0.629 · 0.628 |
| **six-head CNN, SGD, MGDA-GN** | 0.544 [0.525, 0.562] | 0.591 [0.573, 0.615] | 0.598 [0.579, 0.618] | 0.523 · 0.653 | 0.584 · 0.607 | 0.506 · 0.778 | 0.514 · 0.555 | 0.623 · 0.531 |
| **six-head CNN, SGD, MGDA-LN** | 0.576 [0.557, 0.594] | 0.628 [0.613, 0.648] | 0.623 [0.608, 0.636] | 0.587 · 0.697 | 0.578 · 0.629 | 0.574 · 0.622 | 0.513 · 0.540 | 0.547 · 0.552 |
| **six-head CNN, SGD, MGDA-LGN** | 0.604 [0.588, 0.621] | 0.629 [0.604, 0.658] | 0.633 [0.615, 0.652] | 0.539 · 0.653 | 0.559 · 0.637 | 0.704 · 0.770 | 0.509 · 0.492 | 0.628 · 0.590 |
| **six-head CNN, SGD, SVD-PGA** | 0.556 [0.541, 0.570] | 0.635 [0.622, 0.651] | 0.632 [0.620, 0.645] | 0.588 · 0.711 | 0.578 · 0.601 | 0.497 · 0.718 | 0.501 · 0.566 | 0.631 · 0.654 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.569 [0.551, 0.586] | 0.618 [0.599, 0.641] | 0.617 [0.601, 0.633] | 0.539 · 0.651 | 0.554 · 0.621 | 0.500 · 0.773 | 0.540 · 0.556 | 0.627 · 0.597 |
| **six-head CNN, SGD, UPGrad** | 0.575 [0.558, 0.592] | 0.633 [0.615, 0.654] | 0.632 [0.616, 0.647] | 0.589 · 0.710 | 0.588 · 0.671 | 0.589 · 0.782 | 0.481 · 0.500 | 0.621 · 0.581 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.481 · 0.532 | 0.433 · 0.339 | 0.481 · 0.671 |
| **six-head CNN, SGD, MGDA** | 0.515 · 0.542 | 0.564 · 0.491 | 0.530 · 0.710 |
| **six-head CNN, SGD, MGDA-GN** | 0.485 · 0.524 | 0.533 · 0.415 | 0.478 · 0.648 |
| **six-head CNN, SGD, MGDA-LN** | 0.529 · 0.552 | 0.493 · 0.330 | 0.476 · 0.712 |
| **six-head CNN, SGD, MGDA-LGN** | 0.497 · 0.529 | 0.515 · 0.406 | 0.541 · 0.713 |
| **six-head CNN, SGD, SVD-PGA** | 0.469 · 0.536 | 0.520 · 0.464 | 0.468 · 0.689 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.524 · 0.576 | 0.532 · 0.406 | 0.456 · 0.674 |
| **six-head CNN, SGD, UPGrad** | 0.474 · 0.551 | 0.536 · 0.427 | 0.513 · 0.691 |
