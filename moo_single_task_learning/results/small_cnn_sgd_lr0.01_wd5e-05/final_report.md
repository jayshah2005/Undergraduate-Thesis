# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.01_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, UPGrad: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.866 [0.849, 0.881] | 0.907 [0.893, 0.921] | 0.959 [0.954, 0.964] | 0.615 · 0.679 | 0.945 · 0.981 | 0.980 · 0.999 | 0.875 · 0.893 | 0.915 · 0.974 |
| **six-head CNN, SGD, MGDA** | 0.848 [0.831, 0.864] | 0.918 [0.906, 0.930] | 0.962 [0.955, 0.968] | 0.560 · 0.681 | 0.930 · 0.984 | 0.985 · 0.998 | 0.890 · 0.936 | 0.875 · 0.943 |
| **six-head CNN, SGD, MGDA-GN** | 0.839 [0.822, 0.855] | 0.934 [0.923, 0.945] | 0.971 [0.965, 0.976] | 0.515 · 0.579 | 0.990 · 0.999 | 0.975 · 0.992 | 0.795 · 0.952 | 0.920 · 0.997 |
| **six-head CNN, SGD, MGDA-LN** | 0.874 [0.860, 0.888] | 0.948 [0.935, 0.959] | 0.977 [0.971, 0.982] | 0.605 · 0.703 | 0.955 · 0.986 | 0.995 · 1.000 | 0.955 · 0.986 | 0.860 · 0.967 |
| **six-head CNN, SGD, MGDA-LGN** | 0.827 [0.812, 0.841] | 0.933 [0.924, 0.942] | 0.970 [0.965, 0.975] | 0.375 · 0.508 | 0.950 · 0.999 | 0.990 · 0.997 | 0.940 · 0.974 | 0.880 · 0.952 |
| **six-head CNN, SGD, SVD-PGA** | 0.889 [0.875, 0.903] | 0.939 [0.929, 0.948] | 0.974 [0.968, 0.978] | 0.570 · 0.604 | 0.980 · 0.994 | 1.000 · 1.000 | 0.970 · 0.995 | 0.925 · 0.969 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.843 [0.827, 0.859] | 0.921 [0.910, 0.931] | 0.964 [0.958, 0.970] | 0.450 · 0.592 | 0.925 · 0.996 | 0.995 · 1.000 | 0.990 · 0.996 | 0.855 · 0.977 |
| **six-head CNN, SGD, UPGrad** | 0.897 [0.885, 0.909] | 0.965 [0.957, 0.973] | 0.987 [0.984, 0.989] | 0.585 · 0.684 | 0.965 · 0.981 | 1.000 · 1.000 | 0.980 · 0.979 | 0.955 · 0.998 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.653 [0.634, 0.672] | 0.508 [0.484, 0.540] | 0.688 [0.672, 0.704] | 0.665 · 0.577 | 0.693 · 0.605 | 0.575 · 0.529 | 0.552 · 0.227 | 0.682 · 0.452 |
| **six-head CNN, SGD, MGDA** | 0.585 [0.568, 0.601] | 0.436 [0.415, 0.466] | 0.616 [0.603, 0.627] | 0.500 · 0.388 | 0.701 · 0.625 | 0.498 · 0.348 | 0.574 · 0.223 | 0.607 · 0.446 |
| **six-head CNN, SGD, MGDA-GN** | 0.668 [0.651, 0.686] | 0.497 [0.474, 0.524] | 0.679 [0.664, 0.694] | 0.655 · 0.581 | 0.701 · 0.630 | 0.665 · 0.495 | 0.533 · 0.217 | 0.708 · 0.430 |
| **six-head CNN, SGD, MGDA-LN** | 0.624 [0.608, 0.641] | 0.473 [0.449, 0.507] | 0.673 [0.659, 0.688] | 0.673 · 0.545 | 0.701 · 0.623 | 0.517 · 0.496 | 0.536 · 0.218 | 0.704 · 0.443 |
| **six-head CNN, SGD, MGDA-LGN** | 0.632 [0.618, 0.646] | 0.451 [0.427, 0.482] | 0.657 [0.643, 0.671] | 0.676 · 0.544 | 0.701 · 0.638 | 0.541 · 0.455 | 0.550 · 0.201 | 0.706 · 0.468 |
| **six-head CNN, SGD, SVD-PGA** | 0.611 [0.598, 0.624] | 0.448 [0.431, 0.471] | 0.650 [0.635, 0.663] | 0.668 · 0.573 | 0.709 · 0.641 | 0.509 · 0.490 | 0.506 · 0.215 | 0.694 · 0.443 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.648 [0.632, 0.664] | 0.495 [0.474, 0.523] | 0.684 [0.671, 0.698] | 0.682 · 0.575 | 0.686 · 0.644 | 0.618 · 0.539 | 0.558 · 0.232 | 0.708 · 0.435 |
| **six-head CNN, SGD, UPGrad** | 0.622 [0.607, 0.636] | 0.494 [0.470, 0.523] | 0.666 [0.653, 0.679] | 0.649 · 0.566 | 0.701 · 0.634 | 0.507 · 0.389 | 0.552 · 0.263 | 0.693 · 0.449 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.570 · 0.481 | 0.497 · 0.562 | 0.493 · 0.096 |
| **six-head CNN, SGD, MGDA** | 0.477 · 0.421 | 0.462 · 0.564 | 0.534 · 0.110 |
| **six-head CNN, SGD, MGDA-GN** | 0.518 · 0.386 | 0.539 · 0.577 | 0.506 · 0.133 |
| **six-head CNN, SGD, MGDA-LN** | 0.509 · 0.467 | 0.443 · 0.522 | 0.540 · 0.122 |
| **six-head CNN, SGD, MGDA-LGN** | 0.504 · 0.438 | 0.447 · 0.489 | 0.500 · 0.121 |
| **six-head CNN, SGD, SVD-PGA** | 0.507 · 0.444 | 0.426 · 0.477 | 0.527 · 0.142 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.511 · 0.473 | 0.478 · 0.544 | 0.513 · 0.141 |
| **six-head CNN, SGD, UPGrad** | 0.501 · 0.494 | 0.450 · 0.549 | 0.484 · 0.101 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.713 [0.695, 0.730] | 0.499 [0.475, 0.530] | 0.771 [0.758, 0.784] | 0.743 · 0.563 | 0.783 · 0.603 | 0.608 · 0.515 | 0.588 · 0.215 | 0.759 · 0.451 |
| **six-head CNN, SGD, MGDA** | 0.637 [0.621, 0.652] | 0.376 [0.354, 0.408] | 0.667 [0.656, 0.677] | 0.500 · 0.298 | 0.780 · 0.612 | 0.534 · 0.347 | 0.657 · 0.215 | 0.673 · 0.430 |
| **six-head CNN, SGD, MGDA-GN** | 0.747 [0.731, 0.763] | 0.489 [0.464, 0.516] | 0.762 [0.750, 0.773] | 0.754 · 0.579 | 0.791 · 0.617 | 0.728 · 0.487 | 0.596 · 0.205 | 0.795 · 0.426 |
| **six-head CNN, SGD, MGDA-LN** | 0.693 [0.678, 0.708] | 0.457 [0.434, 0.492] | 0.749 [0.737, 0.760] | 0.763 · 0.536 | 0.780 · 0.612 | 0.543 · 0.489 | 0.624 · 0.212 | 0.759 · 0.439 |
| **six-head CNN, SGD, MGDA-LGN** | 0.695 [0.681, 0.709] | 0.422 [0.398, 0.456] | 0.715 [0.701, 0.729] | 0.728 · 0.486 | 0.791 · 0.625 | 0.588 · 0.440 | 0.639 · 0.184 | 0.738 · 0.447 |
| **six-head CNN, SGD, SVD-PGA** | 0.681 [0.669, 0.693] | 0.430 [0.414, 0.453] | 0.722 [0.710, 0.735] | 0.760 · 0.569 | 0.777 · 0.627 | 0.509 · 0.477 | 0.598 · 0.201 | 0.782 · 0.439 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.724 [0.709, 0.739] | 0.484 [0.463, 0.515] | 0.764 [0.755, 0.775] | 0.777 · 0.569 | 0.764 · 0.629 | 0.645 · 0.530 | 0.645 · 0.218 | 0.795 · 0.433 |
| **six-head CNN, SGD, UPGrad** | 0.699 [0.687, 0.712] | 0.482 [0.459, 0.509] | 0.748 [0.737, 0.759] | 0.747 · 0.560 | 0.776 · 0.628 | 0.560 · 0.388 | 0.636 · 0.258 | 0.770 · 0.445 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.570 · 0.481 | 0.496 · 0.008 | 0.497 · 0.562 | 0.493 · 0.096 |
| **six-head CNN, SGD, MGDA** | 0.477 · 0.421 | 0.386 · 0.005 | 0.462 · 0.564 | 0.534 · 0.110 |
| **six-head CNN, SGD, MGDA-GN** | 0.518 · 0.386 | 0.498 · 0.005 | 0.539 · 0.577 | 0.506 · 0.133 |
| **six-head CNN, SGD, MGDA-LN** | 0.509 · 0.467 | 0.466 · 0.006 | 0.443 · 0.522 | 0.540 · 0.122 |
| **six-head CNN, SGD, MGDA-LGN** | 0.504 · 0.438 | 0.446 · 0.004 | 0.447 · 0.489 | 0.500 · 0.121 |
| **six-head CNN, SGD, SVD-PGA** | 0.507 · 0.444 | 0.486 · 0.004 | 0.426 · 0.477 | 0.527 · 0.142 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.511 · 0.473 | 0.492 · 0.010 | 0.478 · 0.544 | 0.513 · 0.141 |
| **six-head CNN, SGD, UPGrad** | 0.501 · 0.494 | 0.486 · 0.004 | 0.450 · 0.549 | 0.484 · 0.101 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.675 [0.661, 0.688] | 0.838 [0.830, 0.847] | 0.737 [0.724, 0.748] | 0.678 · 0.853 | 0.640 · 0.843 | 0.733 · 0.912 | 0.644 · 0.771 | 0.706 · 0.866 |
| **six-head CNN, SGD, MGDA** | 0.683 [0.668, 0.697] | 0.829 [0.819, 0.840] | 0.742 [0.729, 0.755] | 0.657 · 0.847 | 0.684 · 0.832 | 0.734 · 0.878 | 0.652 · 0.772 | 0.709 · 0.872 |
| **six-head CNN, SGD, MGDA-GN** | 0.685 [0.672, 0.699] | 0.846 [0.837, 0.856] | 0.759 [0.748, 0.770] | 0.662 · 0.833 | 0.681 · 0.871 | 0.703 · 0.893 | 0.683 · 0.785 | 0.700 · 0.881 |
| **six-head CNN, SGD, MGDA-LN** | 0.670 [0.656, 0.683] | 0.829 [0.820, 0.840] | 0.734 [0.722, 0.746] | 0.654 · 0.834 | 0.669 · 0.855 | 0.714 · 0.905 | 0.644 · 0.765 | 0.696 · 0.869 |
| **six-head CNN, SGD, MGDA-LGN** | 0.682 [0.666, 0.698] | 0.830 [0.823, 0.839] | 0.742 [0.732, 0.753] | 0.564 · 0.819 | 0.685 · 0.832 | 0.770 · 0.911 | 0.669 · 0.766 | 0.707 · 0.882 |
| **six-head CNN, SGD, SVD-PGA** | 0.691 [0.680, 0.704] | 0.846 [0.838, 0.854] | 0.755 [0.745, 0.766] | 0.668 · 0.819 | 0.685 · 0.842 | 0.759 · 0.912 | 0.656 · 0.805 | 0.714 · 0.879 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.688 [0.677, 0.699] | 0.838 [0.827, 0.849] | 0.753 [0.741, 0.766] | 0.636 · 0.847 | 0.676 · 0.829 | 0.736 · 0.888 | 0.667 · 0.782 | 0.728 · 0.866 |
| **six-head CNN, SGD, UPGrad** | 0.700 [0.688, 0.711] | 0.853 [0.846, 0.861] | 0.758 [0.748, 0.768] | 0.677 · 0.853 | 0.684 · 0.863 | 0.771 · 0.915 | 0.648 · 0.790 | 0.725 · 0.869 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.491 · 0.526 | 0.545 · 0.961 | 0.504 · 0.367 | 0.485 · 0.651 |
| **six-head CNN, SGD, MGDA** | 0.487 · 0.523 | 0.494 · 0.947 | 0.498 · 0.386 | 0.503 · 0.666 |
| **six-head CNN, SGD, MGDA-GN** | 0.471 · 0.526 | 0.500 · 0.956 | 0.533 · 0.444 | 0.482 · 0.690 |
| **six-head CNN, SGD, MGDA-LN** | 0.468 · 0.538 | 0.477 · 0.949 | 0.517 · 0.387 | 0.487 · 0.655 |
| **six-head CNN, SGD, MGDA-LGN** | 0.516 · 0.578 | 0.549 · 0.946 | 0.554 · 0.430 | 0.487 · 0.693 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.543 | 0.498 · 0.965 | 0.524 · 0.401 | 0.492 · 0.689 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.488 · 0.517 | 0.549 · 0.949 | 0.506 · 0.408 | 0.486 · 0.679 |
| **six-head CNN, SGD, UPGrad** | 0.498 · 0.531 | 0.496 · 0.960 | 0.522 · 0.375 | 0.497 · 0.660 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.586 [0.568, 0.603] | 0.611 [0.592, 0.637] | 0.615 [0.598, 0.632] | 0.587 · 0.700 | 0.603 · 0.609 | 0.629 · 0.773 | 0.536 · 0.511 | 0.612 · 0.594 |
| **six-head CNN, SGD, MGDA** | 0.583 [0.566, 0.599] | 0.618 [0.598, 0.643] | 0.631 [0.613, 0.649] | 0.569 · 0.719 | 0.578 · 0.607 | 0.658 · 0.687 | 0.497 · 0.518 | 0.643 · 0.581 |
| **six-head CNN, SGD, MGDA-GN** | 0.579 [0.562, 0.597] | 0.645 [0.627, 0.667] | 0.645 [0.628, 0.661] | 0.586 · 0.710 | 0.577 · 0.650 | 0.564 · 0.751 | 0.567 · 0.563 | 0.606 · 0.628 |
| **six-head CNN, SGD, MGDA-LN** | 0.571 [0.554, 0.588] | 0.612 [0.594, 0.637] | 0.622 [0.605, 0.639] | 0.567 · 0.692 | 0.571 · 0.654 | 0.573 · 0.775 | 0.539 · 0.558 | 0.655 · 0.585 |
| **six-head CNN, SGD, MGDA-LGN** | 0.595 [0.575, 0.613] | 0.638 [0.621, 0.657] | 0.631 [0.617, 0.647] | 0.484 · 0.666 | 0.600 · 0.650 | 0.695 · 0.778 | 0.554 · 0.512 | 0.622 · 0.655 |
| **six-head CNN, SGD, SVD-PGA** | 0.603 [0.589, 0.618] | 0.645 [0.627, 0.667] | 0.649 [0.634, 0.665] | 0.588 · 0.715 | 0.583 · 0.575 | 0.682 · 0.800 | 0.541 · 0.592 | 0.661 · 0.622 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.594 [0.581, 0.608] | 0.633 [0.613, 0.656] | 0.641 [0.624, 0.658] | 0.551 · 0.729 | 0.577 · 0.587 | 0.649 · 0.705 | 0.562 · 0.530 | 0.638 · 0.552 |
| **six-head CNN, SGD, UPGrad** | 0.599 [0.585, 0.614] | 0.630 [0.612, 0.654] | 0.638 [0.623, 0.654] | 0.597 · 0.701 | 0.578 · 0.622 | 0.681 · 0.794 | 0.519 · 0.544 | 0.629 · 0.580 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.491 · 0.526 | 0.504 · 0.367 | 0.485 · 0.651 |
| **six-head CNN, SGD, MGDA** | 0.487 · 0.523 | 0.498 · 0.386 | 0.503 · 0.666 |
| **six-head CNN, SGD, MGDA-GN** | 0.471 · 0.526 | 0.533 · 0.444 | 0.482 · 0.690 |
| **six-head CNN, SGD, MGDA-LN** | 0.468 · 0.538 | 0.517 · 0.387 | 0.487 · 0.655 |
| **six-head CNN, SGD, MGDA-LGN** | 0.516 · 0.578 | 0.554 · 0.430 | 0.487 · 0.693 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.543 | 0.524 · 0.401 | 0.492 · 0.689 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.488 · 0.517 | 0.506 · 0.408 | 0.486 · 0.679 |
| **six-head CNN, SGD, UPGrad** | 0.498 · 0.531 | 0.522 · 0.375 | 0.497 · 0.660 |
