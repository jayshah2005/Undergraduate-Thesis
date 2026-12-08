# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.908 [0.897, 0.919] | 0.955 [0.948, 0.962] | 0.980 [0.976, 0.983] | 0.625 · 0.658 | 0.975 · 0.992 | 0.995 · 0.999 | 0.945 · 0.983 | 1.000 · 1.000 |
| **six-head CNN, SGD, MGDA** | 0.871 [0.854, 0.887] | 0.935 [0.924, 0.946] | 0.968 [0.961, 0.974] | 0.640 · 0.688 | 0.885 · 0.954 | 0.985 · 1.000 | 0.925 · 0.970 | 0.920 · 0.988 |
| **six-head CNN, SGD, MGDA-GN** | 0.882 [0.867, 0.896] | 0.958 [0.952, 0.965] | 0.982 [0.979, 0.985] | 0.550 · 0.630 | 0.955 · 0.994 | 1.000 · 1.000 | 0.930 · 0.960 | 0.975 · 0.999 |
| **six-head CNN, SGD, MGDA-LN** | 0.876 [0.862, 0.891] | 0.929 [0.917, 0.940] | 0.968 [0.962, 0.974] | 0.590 · 0.631 | 0.900 · 0.975 | 0.970 · 0.999 | 0.970 · 0.979 | 0.950 · 0.994 |
| **six-head CNN, SGD, MGDA-LGN** | 0.875 [0.861, 0.888] | 0.953 [0.944, 0.961] | 0.980 [0.976, 0.983] | 0.550 · 0.623 | 0.975 · 0.992 | 0.980 · 0.997 | 0.925 · 0.959 | 0.945 · 1.000 |
| **six-head CNN, SGD, SVD-PGA** | 0.877 [0.862, 0.891] | 0.927 [0.915, 0.938] | 0.971 [0.965, 0.975] | 0.590 · 0.629 | 0.970 · 0.998 | 0.985 · 0.999 | 0.900 · 0.947 | 0.940 · 0.995 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.882 [0.868, 0.896] | 0.944 [0.936, 0.951] | 0.976 [0.972, 0.980] | 0.560 · 0.647 | 0.950 · 0.996 | 0.995 · 1.000 | 0.940 · 0.980 | 0.965 · 0.996 |
| **six-head CNN, SGD, UPGrad** | 0.928 [0.919, 0.937] | 0.963 [0.959, 0.968] | 0.983 [0.980, 0.985] | 0.715 · 0.623 | 0.980 · 1.000 | 0.990 · 1.000 | 0.980 · 0.996 | 0.975 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.636 [0.622, 0.650] | 0.491 [0.478, 0.513] | 0.681 [0.668, 0.694] | 0.680 · 0.540 | 0.701 · 0.631 | 0.507 · 0.509 | 0.506 · 0.207 | 0.667 · 0.441 |
| **six-head CNN, SGD, MGDA** | 0.560 [0.541, 0.579] | 0.449 [0.425, 0.477] | 0.625 [0.609, 0.642] | 0.438 · 0.357 | 0.693 · 0.640 | 0.514 · 0.455 | 0.464 · 0.231 | 0.583 · 0.434 |
| **six-head CNN, SGD, MGDA-GN** | 0.612 [0.592, 0.632] | 0.445 [0.429, 0.470] | 0.656 [0.641, 0.671] | 0.557 · 0.484 | 0.709 · 0.626 | 0.523 · 0.492 | 0.515 · 0.266 | 0.708 · 0.441 |
| **six-head CNN, SGD, MGDA-LN** | 0.629 [0.615, 0.644] | 0.509 [0.486, 0.538] | 0.691 [0.678, 0.704] | 0.593 · 0.566 | 0.715 · 0.592 | 0.548 · 0.434 | 0.501 · 0.185 | 0.699 · 0.411 |
| **six-head CNN, SGD, MGDA-LGN** | 0.620 [0.598, 0.640] | 0.450 [0.424, 0.489] | 0.657 [0.637, 0.676] | 0.649 · 0.526 | 0.709 · 0.636 | 0.498 · 0.463 | 0.523 · 0.222 | 0.690 · 0.496 |
| **six-head CNN, SGD, SVD-PGA** | 0.636 [0.616, 0.654] | 0.459 [0.442, 0.486] | 0.669 [0.650, 0.688] | 0.532 · 0.468 | 0.709 · 0.630 | 0.633 · 0.442 | 0.532 · 0.255 | 0.708 · 0.442 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.657 [0.639, 0.674] | 0.464 [0.438, 0.501] | 0.686 [0.666, 0.706] | 0.612 · 0.531 | 0.709 · 0.578 | 0.677 · 0.490 | 0.511 · 0.273 | 0.718 · 0.421 |
| **six-head CNN, SGD, UPGrad** | 0.602 [0.586, 0.618] | 0.478 [0.459, 0.501] | 0.664 [0.653, 0.675] | 0.529 · 0.510 | 0.701 · 0.601 | 0.498 · 0.484 | 0.542 · 0.206 | 0.690 · 0.440 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.588 · 0.482 | 0.455 · 0.529 | 0.489 · 0.101 |
| **six-head CNN, SGD, MGDA** | 0.559 · 0.514 | 0.429 · 0.509 | 0.446 · 0.104 |
| **six-head CNN, SGD, MGDA-GN** | 0.475 · 0.390 | 0.472 · 0.477 | 0.487 · 0.175 |
| **six-head CNN, SGD, MGDA-LN** | 0.520 · 0.554 | 0.508 · 0.533 | 0.506 · 0.201 |
| **six-head CNN, SGD, MGDA-LGN** | 0.507 · 0.466 | 0.466 · 0.477 | 0.541 · 0.142 |
| **six-head CNN, SGD, SVD-PGA** | 0.510 · 0.480 | 0.495 · 0.481 | 0.517 · 0.150 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.514 · 0.463 | 0.504 · 0.479 | 0.512 · 0.159 |
| **six-head CNN, SGD, UPGrad** | 0.519 · 0.467 | 0.477 · 0.528 | 0.488 · 0.108 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.693 [0.680, 0.706] | 0.472 [0.458, 0.496] | 0.745 [0.732, 0.758] | 0.766 · 0.526 | 0.784 · 0.617 | 0.519 · 0.489 | 0.538 · 0.188 | 0.756 · 0.440 |
| **six-head CNN, SGD, MGDA** | 0.604 [0.586, 0.622] | 0.417 [0.394, 0.447] | 0.699 [0.685, 0.713] | 0.480 · 0.275 | 0.783 · 0.628 | 0.521 · 0.447 | 0.500 · 0.218 | 0.645 · 0.424 |
| **six-head CNN, SGD, MGDA-GN** | 0.691 [0.673, 0.710] | 0.430 [0.414, 0.454] | 0.738 [0.726, 0.751] | 0.655 · 0.453 | 0.791 · 0.611 | 0.580 · 0.486 | 0.594 · 0.253 | 0.795 · 0.436 |
| **six-head CNN, SGD, MGDA-LN** | 0.703 [0.690, 0.716] | 0.493 [0.470, 0.522] | 0.765 [0.755, 0.776] | 0.719 · 0.552 | 0.784 · 0.575 | 0.590 · 0.431 | 0.563 · 0.175 | 0.782 · 0.408 |
| **six-head CNN, SGD, MGDA-LGN** | 0.676 [0.656, 0.697] | 0.424 [0.396, 0.464] | 0.717 [0.700, 0.733] | 0.725 · 0.511 | 0.729 · 0.616 | 0.534 · 0.449 | 0.600 · 0.208 | 0.759 · 0.488 |
| **six-head CNN, SGD, SVD-PGA** | 0.713 [0.695, 0.732] | 0.442 [0.425, 0.469] | 0.742 [0.727, 0.757] | 0.644 · 0.435 | 0.762 · 0.615 | 0.699 · 0.435 | 0.605 · 0.240 | 0.795 · 0.440 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.737 [0.720, 0.753] | 0.452 [0.426, 0.491] | 0.761 [0.744, 0.777] | 0.695 · 0.501 | 0.799 · 0.564 | 0.742 · 0.481 | 0.591 · 0.262 | 0.801 · 0.418 |
| **six-head CNN, SGD, UPGrad** | 0.678 [0.663, 0.692] | 0.459 [0.440, 0.482] | 0.739 [0.729, 0.748] | 0.683 · 0.505 | 0.791 · 0.585 | 0.502 · 0.477 | 0.608 · 0.202 | 0.772 · 0.435 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.588 · 0.482 | 0.486 · 0.005 | 0.455 · 0.529 | 0.489 · 0.101 |
| **six-head CNN, SGD, MGDA** | 0.559 · 0.514 | 0.452 · 0.005 | 0.429 · 0.509 | 0.446 · 0.104 |
| **six-head CNN, SGD, MGDA-GN** | 0.475 · 0.390 | 0.474 · 0.004 | 0.472 · 0.477 | 0.487 · 0.175 |
| **six-head CNN, SGD, MGDA-LN** | 0.520 · 0.554 | 0.482 · 0.005 | 0.508 · 0.533 | 0.506 · 0.201 |
| **six-head CNN, SGD, MGDA-LGN** | 0.507 · 0.466 | 0.436 · 0.005 | 0.466 · 0.477 | 0.541 · 0.142 |
| **six-head CNN, SGD, SVD-PGA** | 0.510 · 0.480 | 0.462 · 0.005 | 0.495 · 0.481 | 0.517 · 0.150 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.514 · 0.463 | 0.482 · 0.004 | 0.504 · 0.479 | 0.512 · 0.159 |
| **six-head CNN, SGD, UPGrad** | 0.519 · 0.467 | 0.496 · 0.006 | 0.477 · 0.528 | 0.488 · 0.108 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.698 [0.688, 0.706] | 0.845 [0.840, 0.852] | 0.756 [0.747, 0.765] | 0.681 · 0.846 | 0.684 · 0.863 | 0.780 · 0.912 | 0.667 · 0.772 | 0.695 · 0.875 |
| **six-head CNN, SGD, MGDA** | 0.685 [0.670, 0.699] | 0.841 [0.831, 0.852] | 0.745 [0.732, 0.760] | 0.632 · 0.847 | 0.667 · 0.833 | 0.748 · 0.899 | 0.667 · 0.780 | 0.707 · 0.868 |
| **six-head CNN, SGD, MGDA-GN** | 0.686 [0.674, 0.698] | 0.844 [0.836, 0.853] | 0.753 [0.743, 0.763] | 0.674 · 0.840 | 0.684 · 0.870 | 0.728 · 0.905 | 0.656 · 0.790 | 0.707 · 0.870 |
| **six-head CNN, SGD, MGDA-LN** | 0.702 [0.689, 0.716] | 0.847 [0.839, 0.856] | 0.760 [0.749, 0.771] | 0.613 · 0.860 | 0.694 · 0.836 | 0.740 · 0.905 | 0.681 · 0.790 | 0.753 · 0.882 |
| **six-head CNN, SGD, MGDA-LGN** | 0.691 [0.680, 0.703] | 0.838 [0.830, 0.846] | 0.751 [0.740, 0.762] | 0.672 · 0.852 | 0.653 · 0.806 | 0.758 · 0.903 | 0.667 · 0.789 | 0.724 · 0.881 |
| **six-head CNN, SGD, SVD-PGA** | 0.685 [0.672, 0.698] | 0.844 [0.837, 0.851] | 0.751 [0.740, 0.761] | 0.643 · 0.835 | 0.684 · 0.854 | 0.765 · 0.908 | 0.654 · 0.787 | 0.704 · 0.877 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.690 [0.678, 0.702] | 0.845 [0.837, 0.855] | 0.763 [0.752, 0.772] | 0.671 · 0.843 | 0.684 · 0.871 | 0.753 · 0.911 | 0.669 · 0.789 | 0.701 · 0.865 |
| **six-head CNN, SGD, UPGrad** | 0.684 [0.671, 0.696] | 0.847 [0.840, 0.855] | 0.757 [0.747, 0.767] | 0.665 · 0.859 | 0.663 · 0.838 | 0.703 · 0.909 | 0.681 · 0.783 | 0.722 · 0.881 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.476 · 0.520 | 0.498 · 0.947 | 0.528 · 0.401 | 0.501 · 0.692 |
| **six-head CNN, SGD, MGDA** | 0.496 · 0.526 | 0.533 · 0.959 | 0.549 · 0.434 | 0.481 · 0.673 |
| **six-head CNN, SGD, MGDA-GN** | 0.491 · 0.548 | 0.490 · 0.966 | 0.519 · 0.411 | 0.468 · 0.717 |
| **six-head CNN, SGD, MGDA-LN** | 0.553 · 0.621 | 0.640 · 0.954 | 0.503 · 0.414 | 0.517 · 0.725 |
| **six-head CNN, SGD, MGDA-LGN** | 0.483 · 0.537 | 0.524 · 0.947 | 0.531 · 0.436 | 0.501 · 0.701 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.578 | 0.481 · 0.963 | 0.516 · 0.402 | 0.484 · 0.684 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.482 · 0.550 | 0.485 · 0.950 | 0.517 · 0.430 | 0.497 · 0.728 |
| **six-head CNN, SGD, UPGrad** | 0.484 · 0.529 | 0.539 · 0.953 | 0.514 · 0.402 | 0.472 · 0.699 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.605 [0.594, 0.616] | 0.645 [0.631, 0.661] | 0.639 [0.626, 0.653] | 0.602 · 0.728 | 0.578 · 0.606 | 0.704 · 0.773 | 0.562 · 0.527 | 0.599 · 0.627 |
| **six-head CNN, SGD, MGDA** | 0.595 [0.577, 0.613] | 0.635 [0.612, 0.663] | 0.639 [0.620, 0.659] | 0.564 · 0.708 | 0.591 · 0.602 | 0.649 · 0.786 | 0.555 · 0.528 | 0.611 · 0.587 |
| **six-head CNN, SGD, MGDA-GN** | 0.589 [0.574, 0.604] | 0.658 [0.638, 0.680] | 0.649 [0.635, 0.664] | 0.608 · 0.749 | 0.578 · 0.678 | 0.612 · 0.775 | 0.541 · 0.566 | 0.630 · 0.665 |
| **six-head CNN, SGD, MGDA-LN** | 0.619 [0.603, 0.635] | 0.669 [0.647, 0.692] | 0.662 [0.648, 0.676] | 0.578 · 0.748 | 0.604 · 0.661 | 0.636 · 0.754 | 0.567 · 0.572 | 0.660 · 0.634 |
| **six-head CNN, SGD, MGDA-LGN** | 0.608 [0.595, 0.620] | 0.654 [0.634, 0.679] | 0.655 [0.640, 0.669] | 0.612 · 0.748 | 0.577 · 0.601 | 0.676 · 0.763 | 0.562 · 0.591 | 0.630 · 0.651 |
| **six-head CNN, SGD, SVD-PGA** | 0.591 [0.575, 0.606] | 0.644 [0.626, 0.666] | 0.649 [0.634, 0.663] | 0.574 · 0.729 | 0.584 · 0.657 | 0.679 · 0.794 | 0.534 · 0.569 | 0.613 · 0.640 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.599 [0.585, 0.613] | 0.667 [0.646, 0.691] | 0.663 [0.650, 0.676] | 0.605 · 0.745 | 0.578 · 0.665 | 0.660 · 0.799 | 0.562 · 0.557 | 0.624 · 0.660 |
| **six-head CNN, SGD, UPGrad** | 0.580 [0.566, 0.595] | 0.650 [0.632, 0.674] | 0.650 [0.637, 0.664] | 0.588 · 0.732 | 0.566 · 0.610 | 0.559 · 0.772 | 0.575 · 0.572 | 0.632 · 0.626 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.476 · 0.520 | 0.528 · 0.401 | 0.501 · 0.692 |
| **six-head CNN, SGD, MGDA** | 0.496 · 0.526 | 0.549 · 0.434 | 0.481 · 0.673 |
| **six-head CNN, SGD, MGDA-GN** | 0.491 · 0.548 | 0.519 · 0.411 | 0.468 · 0.717 |
| **six-head CNN, SGD, MGDA-LN** | 0.553 · 0.621 | 0.503 · 0.414 | 0.517 · 0.725 |
| **six-head CNN, SGD, MGDA-LGN** | 0.483 · 0.537 | 0.531 · 0.436 | 0.501 · 0.701 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.578 | 0.516 · 0.402 | 0.484 · 0.684 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.482 · 0.550 | 0.517 · 0.430 | 0.497 · 0.728 |
| **six-head CNN, SGD, UPGrad** | 0.484 · 0.529 | 0.514 · 0.402 | 0.472 · 0.699 |
