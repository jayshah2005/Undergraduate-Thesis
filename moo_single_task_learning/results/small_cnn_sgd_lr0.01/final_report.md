# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.01`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4
- six-head CNN, SGD, UPGrad: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.893 [0.880, 0.906] | 0.941 [0.930, 0.952] | 0.967 [0.962, 0.971] | 0.645 · 0.701 | 0.945 · 0.956 | 0.990 · 1.000 | 0.965 · 0.986 | 0.920 · 1.000 |
| **six-head CNN, SGD, MGDA** | 0.846 [0.828, 0.862] | 0.911 [0.898, 0.923] | 0.959 [0.952, 0.965] | 0.560 · 0.605 | 0.905 · 0.953 | 0.975 · 0.998 | 0.860 · 0.872 | 0.930 · 0.995 |
| **six-head CNN, SGD, MGDA-GN** | 0.873 [0.858, 0.887] | 0.955 [0.947, 0.962] | 0.980 [0.976, 0.984] | 0.515 · 0.584 | 0.960 · 0.998 | 0.985 · 1.000 | 0.975 · 0.999 | 0.930 · 0.996 |
| **six-head CNN, SGD, MGDA-LN** | 0.843 [0.829, 0.858] | 0.924 [0.911, 0.938] | 0.968 [0.962, 0.973] | 0.495 · 0.568 | 0.950 · 0.994 | 0.985 · 1.000 | 0.940 · 0.956 | 0.845 · 0.935 |
| **six-head CNN, SGD, MGDA-LGN** | 0.865 [0.850, 0.880] | 0.936 [0.926, 0.946] | 0.972 [0.967, 0.976] | 0.560 · 0.618 | 0.940 · 0.980 | 0.995 · 1.000 | 0.920 · 0.978 | 0.910 · 0.971 |
| **six-head CNN, SGD, SVD-PGA** | 0.857 [0.843, 0.870] | 0.918 [0.907, 0.928] | 0.965 [0.959, 0.970] | 0.485 · 0.571 | 0.975 · 1.000 | 0.959 · 0.988 | 0.915 · 0.932 | 0.950 · 0.999 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.872 [0.859, 0.885] | 0.931 [0.920, 0.941] | 0.973 [0.968, 0.977] | 0.595 · 0.659 | 0.970 · 0.999 | 0.975 · 1.000 | 0.995 · 0.999 | 0.825 · 0.967 |
| **six-head CNN, SGD, UPGrad** | 0.881 [0.867, 0.894] | 0.954 [0.944, 0.964] | 0.982 [0.978, 0.985] | 0.585 · 0.674 | 0.945 · 0.987 | 0.995 · 1.000 | 0.975 · 0.991 | 0.905 · 0.973 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.634 [0.623, 0.644] | 0.496 [0.477, 0.518] | 0.674 [0.662, 0.685] | 0.665 · 0.571 | 0.701 · 0.636 | 0.500 · 0.446 | 0.531 · 0.295 | 0.684 · 0.412 |
| **six-head CNN, SGD, MGDA** | 0.597 [0.585, 0.609] | 0.395 [0.385, 0.414] | 0.608 [0.595, 0.620] | 0.500 · 0.357 | 0.701 · 0.625 | 0.520 · 0.381 | 0.542 · 0.264 | 0.698 · 0.416 |
| **six-head CNN, SGD, MGDA-GN** | 0.622 [0.602, 0.640] | 0.480 [0.454, 0.512] | 0.669 [0.651, 0.687] | 0.625 · 0.567 | 0.709 · 0.615 | 0.555 · 0.465 | 0.529 · 0.274 | 0.704 · 0.467 |
| **six-head CNN, SGD, MGDA-LN** | 0.609 [0.598, 0.619] | 0.496 [0.480, 0.519] | 0.693 [0.681, 0.704] | 0.643 · 0.543 | 0.701 · 0.630 | 0.500 · 0.614 | 0.533 · 0.197 | 0.692 · 0.445 |
| **six-head CNN, SGD, MGDA-LGN** | 0.627 [0.611, 0.642] | 0.489 [0.468, 0.518] | 0.684 [0.670, 0.697] | 0.668 · 0.517 | 0.701 · 0.648 | 0.490 · 0.461 | 0.504 · 0.228 | 0.708 · 0.448 |
| **six-head CNN, SGD, SVD-PGA** | 0.632 [0.615, 0.649] | 0.504 [0.482, 0.533] | 0.699 [0.686, 0.710] | 0.674 · 0.549 | 0.701 · 0.625 | 0.566 · 0.559 | 0.510 · 0.231 | 0.713 · 0.438 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.636 [0.619, 0.654] | 0.501 [0.475, 0.535] | 0.691 [0.674, 0.708] | 0.667 · 0.585 | 0.701 · 0.625 | 0.597 · 0.538 | 0.536 · 0.227 | 0.704 · 0.438 |
| **six-head CNN, SGD, UPGrad** | 0.630 [0.617, 0.645] | 0.492 [0.468, 0.523] | 0.691 [0.677, 0.706] | 0.684 · 0.542 | 0.701 · 0.632 | 0.556 · 0.437 | 0.529 · 0.299 | 0.682 · 0.431 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.598 · 0.520 | 0.443 · 0.528 | 0.506 · 0.099 |
| **six-head CNN, SGD, MGDA** | 0.518 · 0.372 | 0.431 · 0.545 | 0.539 · 0.118 |
| **six-head CNN, SGD, MGDA-GN** | 0.470 · 0.463 | 0.449 · 0.522 | 0.533 · 0.147 |
| **six-head CNN, SGD, MGDA-LN** | 0.508 · 0.473 | 0.431 · 0.526 | 0.541 · 0.179 |
| **six-head CNN, SGD, MGDA-LGN** | 0.536 · 0.552 | 0.451 · 0.515 | 0.500 · 0.107 |
| **six-head CNN, SGD, SVD-PGA** | 0.520 · 0.502 | 0.428 · 0.534 | 0.500 · 0.101 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.529 · 0.542 | 0.437 · 0.546 | 0.500 · 0.155 |
| **six-head CNN, SGD, UPGrad** | 0.499 · 0.550 | 0.421 · 0.502 | 0.500 · 0.096 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.694 [0.684, 0.703] | 0.488 [0.469, 0.511] | 0.767 [0.757, 0.775] | 0.763 · 0.565 | 0.791 · 0.636 | 0.500 · 0.442 | 0.574 · 0.285 | 0.767 · 0.410 |
| **six-head CNN, SGD, MGDA** | 0.657 [0.645, 0.668] | 0.325 [0.318, 0.340] | 0.663 [0.653, 0.672] | 0.500 · 0.246 | 0.791 · 0.617 | 0.557 · 0.379 | 0.633 · 0.251 | 0.777 · 0.411 |
| **six-head CNN, SGD, MGDA-GN** | 0.708 [0.691, 0.726] | 0.470 [0.444, 0.499] | 0.754 [0.740, 0.767] | 0.727 · 0.557 | 0.799 · 0.602 | 0.609 · 0.459 | 0.625 · 0.267 | 0.791 · 0.463 |
| **six-head CNN, SGD, MGDA-LN** | 0.682 [0.672, 0.691] | 0.483 [0.465, 0.506] | 0.771 [0.762, 0.780] | 0.746 · 0.532 | 0.791 · 0.618 | 0.500 · 0.608 | 0.627 · 0.195 | 0.767 · 0.440 |
| **six-head CNN, SGD, MGDA-LGN** | 0.659 [0.643, 0.674] | 0.446 [0.422, 0.478] | 0.722 [0.707, 0.735] | 0.691 · 0.455 | 0.761 · 0.632 | 0.508 · 0.457 | 0.560 · 0.212 | 0.718 · 0.420 |
| **six-head CNN, SGD, SVD-PGA** | 0.712 [0.696, 0.728] | 0.495 [0.472, 0.524] | 0.775 [0.765, 0.784] | 0.760 · 0.542 | 0.791 · 0.610 | 0.608 · 0.551 | 0.600 · 0.217 | 0.798 · 0.433 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.713 [0.697, 0.730] | 0.492 [0.465, 0.526] | 0.768 [0.755, 0.781] | 0.751 · 0.582 | 0.791 · 0.611 | 0.622 · 0.527 | 0.624 · 0.212 | 0.791 · 0.436 |
| **six-head CNN, SGD, UPGrad** | 0.713 [0.700, 0.727] | 0.483 [0.459, 0.514] | 0.773 [0.762, 0.783] | 0.772 · 0.539 | 0.780 · 0.626 | 0.625 · 0.435 | 0.625 · 0.293 | 0.759 · 0.418 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.598 · 0.520 | 0.496 · 0.008 | 0.443 · 0.528 | 0.506 · 0.099 |
| **six-head CNN, SGD, MGDA** | 0.518 · 0.372 | 0.400 · 0.005 | 0.431 · 0.545 | 0.539 · 0.118 |
| **six-head CNN, SGD, MGDA-GN** | 0.470 · 0.463 | 0.498 · 0.004 | 0.449 · 0.522 | 0.533 · 0.147 |
| **six-head CNN, SGD, MGDA-LN** | 0.508 · 0.473 | 0.482 · 0.006 | 0.431 · 0.526 | 0.541 · 0.179 |
| **six-head CNN, SGD, MGDA-LGN** | 0.536 · 0.552 | 0.398 · 0.005 | 0.451 · 0.515 | 0.500 · 0.107 |
| **six-head CNN, SGD, SVD-PGA** | 0.520 · 0.502 | 0.498 · 0.007 | 0.428 · 0.534 | 0.500 · 0.101 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.529 · 0.542 | 0.500 · 0.008 | 0.437 · 0.546 | 0.500 · 0.155 |
| **six-head CNN, SGD, UPGrad** | 0.499 · 0.550 | 0.490 · 0.005 | 0.421 · 0.502 | 0.500 · 0.096 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.685 [0.673, 0.698] | 0.842 [0.835, 0.849] | 0.751 [0.742, 0.760] | 0.694 · 0.834 | 0.684 · 0.869 | 0.682 · 0.912 | 0.662 · 0.774 | 0.718 · 0.870 |
| **six-head CNN, SGD, MGDA** | 0.674 [0.662, 0.687] | 0.828 [0.817, 0.840] | 0.741 [0.731, 0.752] | 0.663 · 0.810 | 0.687 · 0.858 | 0.728 · 0.903 | 0.660 · 0.767 | 0.663 · 0.837 |
| **six-head CNN, SGD, MGDA-GN** | 0.698 [0.685, 0.712] | 0.843 [0.835, 0.851] | 0.754 [0.743, 0.764] | 0.665 · 0.832 | 0.681 · 0.846 | 0.734 · 0.893 | 0.688 · 0.798 | 0.739 · 0.873 |
| **six-head CNN, SGD, MGDA-LN** | 0.661 [0.647, 0.675] | 0.815 [0.807, 0.825] | 0.711 [0.699, 0.722] | 0.627 · 0.849 | 0.688 · 0.860 | 0.675 · 0.861 | 0.660 · 0.767 | 0.705 · 0.878 |
| **six-head CNN, SGD, MGDA-LGN** | 0.694 [0.687, 0.702] | 0.839 [0.832, 0.847] | 0.751 [0.742, 0.760] | 0.562 · 0.818 | 0.689 · 0.836 | 0.769 · 0.904 | 0.658 · 0.781 | 0.746 · 0.874 |
| **six-head CNN, SGD, SVD-PGA** | 0.694 [0.680, 0.707] | 0.848 [0.837, 0.859] | 0.762 [0.751, 0.772] | 0.652 · 0.814 | 0.688 · 0.871 | 0.752 · 0.907 | 0.662 · 0.804 | 0.706 · 0.876 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.698 [0.686, 0.712] | 0.848 [0.841, 0.856] | 0.752 [0.742, 0.763] | 0.639 · 0.810 | 0.668 · 0.848 | 0.751 · 0.907 | 0.669 · 0.788 | 0.758 · 0.861 |
| **six-head CNN, SGD, UPGrad** | 0.685 [0.672, 0.698] | 0.844 [0.837, 0.852] | 0.753 [0.742, 0.762] | 0.670 · 0.857 | 0.637 · 0.865 | 0.729 · 0.912 | 0.675 · 0.780 | 0.724 · 0.872 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.510 · 0.547 | 0.494 · 0.946 | 0.514 · 0.374 | 0.457 · 0.659 |
| **six-head CNN, SGD, MGDA** | 0.463 · 0.521 | 0.547 · 0.953 | 0.507 · 0.372 | 0.465 · 0.662 |
| **six-head CNN, SGD, MGDA-GN** | 0.504 · 0.562 | 0.494 · 0.955 | 0.522 · 0.426 | 0.505 · 0.703 |
| **six-head CNN, SGD, MGDA-LN** | 0.489 · 0.532 | 0.543 · 0.943 | 0.521 · 0.397 | 0.445 · 0.647 |
| **six-head CNN, SGD, MGDA-LGN** | 0.507 · 0.581 | 0.551 · 0.949 | 0.577 · 0.483 | 0.494 · 0.636 |
| **six-head CNN, SGD, SVD-PGA** | 0.467 · 0.537 | 0.498 · 0.964 | 0.533 · 0.441 | 0.521 · 0.688 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.504 · 0.576 | 0.543 · 0.968 | 0.549 · 0.422 | 0.498 · 0.686 |
| **six-head CNN, SGD, UPGrad** | 0.483 · 0.543 | 0.543 · 0.947 | 0.528 · 0.397 | 0.477 · 0.686 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.580 [0.564, 0.595] | 0.626 [0.608, 0.649] | 0.636 [0.622, 0.649] | 0.628 · 0.702 | 0.578 · 0.635 | 0.529 · 0.770 | 0.540 · 0.510 | 0.646 · 0.606 |
| **six-head CNN, SGD, MGDA** | 0.575 [0.559, 0.590] | 0.624 [0.607, 0.649] | 0.630 [0.615, 0.644] | 0.576 · 0.710 | 0.578 · 0.621 | 0.612 · 0.737 | 0.556 · 0.517 | 0.597 · 0.635 |
| **six-head CNN, SGD, MGDA-GN** | 0.601 [0.584, 0.617] | 0.651 [0.634, 0.671] | 0.647 [0.631, 0.662] | 0.593 · 0.733 | 0.577 · 0.621 | 0.614 · 0.750 | 0.574 · 0.533 | 0.673 · 0.627 |
| **six-head CNN, SGD, MGDA-LN** | 0.537 [0.519, 0.555] | 0.581 [0.565, 0.605] | 0.576 [0.559, 0.593] | 0.501 · 0.675 | 0.584 · 0.622 | 0.515 · 0.630 | 0.510 · 0.526 | 0.658 · 0.627 |
| **six-head CNN, SGD, MGDA-LGN** | 0.609 [0.600, 0.619] | 0.620 [0.604, 0.642] | 0.637 [0.623, 0.650] | 0.507 · 0.683 | 0.595 · 0.592 | 0.690 · 0.766 | 0.549 · 0.545 | 0.644 · 0.580 |
| **six-head CNN, SGD, SVD-PGA** | 0.588 [0.572, 0.604] | 0.649 [0.629, 0.672] | 0.656 [0.640, 0.671] | 0.576 · 0.720 | 0.584 · 0.667 | 0.655 · 0.779 | 0.502 · 0.547 | 0.612 · 0.591 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.602 [0.585, 0.617] | 0.643 [0.623, 0.666] | 0.643 [0.629, 0.658] | 0.556 · 0.690 | 0.578 · 0.640 | 0.650 · 0.773 | 0.562 · 0.533 | 0.656 · 0.600 |
| **six-head CNN, SGD, UPGrad** | 0.596 [0.580, 0.612] | 0.643 [0.624, 0.665] | 0.640 [0.626, 0.655] | 0.592 · 0.725 | 0.588 · 0.669 | 0.617 · 0.770 | 0.568 · 0.545 | 0.630 · 0.596 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.510 · 0.547 | 0.514 · 0.374 | 0.457 · 0.659 |
| **six-head CNN, SGD, MGDA** | 0.463 · 0.521 | 0.507 · 0.372 | 0.465 · 0.662 |
| **six-head CNN, SGD, MGDA-GN** | 0.504 · 0.562 | 0.522 · 0.426 | 0.505 · 0.703 |
| **six-head CNN, SGD, MGDA-LN** | 0.489 · 0.532 | 0.521 · 0.397 | 0.445 · 0.647 |
| **six-head CNN, SGD, MGDA-LGN** | 0.507 · 0.581 | 0.577 · 0.483 | 0.494 · 0.636 |
| **six-head CNN, SGD, SVD-PGA** | 0.467 · 0.537 | 0.533 · 0.441 | 0.521 · 0.688 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.504 · 0.576 | 0.549 · 0.422 | 0.498 · 0.686 |
| **six-head CNN, SGD, UPGrad** | 0.483 · 0.543 | 0.528 · 0.397 | 0.477 · 0.686 |
