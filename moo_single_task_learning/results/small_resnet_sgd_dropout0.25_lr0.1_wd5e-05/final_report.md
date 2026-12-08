# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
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
| **six-head small ResNet, SGD, LS** | 0.463 [0.445, 0.480] | 0.517 [0.503, 0.534] | 0.753 [0.740, 0.765] | 0.250 · 0.250 | 0.515 · 0.594 | 0.625 · 0.580 | 0.540 · 0.874 | 0.390 · 0.673 |
| **six-head small ResNet, SGD, MGDA** | 0.852 [0.834, 0.870] | 0.875 [0.858, 0.895] | 0.949 [0.939, 0.959] | 0.665 · 0.741 | 0.935 · 0.966 | 0.975 · 0.983 | 0.825 · 0.845 | 0.860 · 0.938 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.823 [0.806, 0.840] | 0.850 [0.835, 0.866] | 0.933 [0.925, 0.941] | 0.530 · 0.565 | 0.955 · 0.967 | 0.980 · 0.997 | 0.800 · 0.924 | 0.850 · 0.990 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.815 [0.800, 0.830] | 0.879 [0.866, 0.891] | 0.935 [0.927, 0.941] | 0.515 · 0.658 | 0.965 · 0.996 | 0.980 · 0.997 | 0.815 · 0.852 | 0.800 · 0.914 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.865 [0.848, 0.881] | 0.913 [0.897, 0.930] | 0.961 [0.953, 0.969] | 0.605 · 0.672 | 0.965 · 0.990 | 0.985 · 0.997 | 0.910 · 0.921 | 0.860 · 0.942 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.831 [0.814, 0.846] | 0.835 [0.819, 0.850] | 0.923 [0.914, 0.931] | 0.540 · 0.605 | 0.955 · 0.969 | 0.960 · 0.984 | 0.825 · 0.932 | 0.875 · 0.958 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.783 [0.768, 0.798] | 0.842 [0.828, 0.856] | 0.932 [0.925, 0.939] | 0.470 · 0.552 | 0.965 · 0.971 | 0.975 · 0.998 | 0.730 · 0.906 | 0.775 · 0.833 |
| **six-head small ResNet, SGD, UPGrad** | 0.927 [0.917, 0.938] | 0.983 [0.978, 0.987] | 0.993 [0.991, 0.995] | 0.685 · 0.790 | 0.990 · 1.000 | 0.990 · 0.999 | 0.985 · 0.997 | 0.985 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.544 [0.534, 0.552] | 0.404 [0.386, 0.432] | 0.566 [0.554, 0.578] | 0.500 · 0.420 | 0.585 · 0.568 | 0.500 · 0.536 | 0.500 · 0.187 | 0.500 · 0.385 |
| **six-head small ResNet, SGD, MGDA** | 0.618 [0.598, 0.636] | 0.448 [0.424, 0.476] | 0.636 [0.616, 0.656] | 0.608 · 0.534 | 0.648 · 0.611 | 0.532 · 0.496 | 0.515 · 0.289 | 0.681 · 0.429 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.658 [0.640, 0.675] | 0.490 [0.471, 0.518] | 0.672 [0.652, 0.691] | 0.669 · 0.551 | 0.701 · 0.585 | 0.647 · 0.496 | 0.511 · 0.270 | 0.631 · 0.341 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.629 [0.614, 0.645] | 0.484 [0.470, 0.507] | 0.683 [0.671, 0.694] | 0.669 · 0.541 | 0.678 · 0.601 | 0.583 · 0.429 | 0.474 · 0.275 | 0.708 · 0.457 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.624 [0.603, 0.645] | 0.468 [0.445, 0.497] | 0.669 [0.649, 0.687] | 0.640 · 0.534 | 0.683 · 0.621 | 0.578 · 0.575 | 0.552 · 0.311 | 0.695 · 0.461 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.597 [0.583, 0.612] | 0.490 [0.470, 0.517] | 0.666 [0.653, 0.679] | 0.556 · 0.531 | 0.695 · 0.613 | 0.500 · 0.407 | 0.515 · 0.217 | 0.679 · 0.501 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.603 [0.589, 0.617] | 0.487 [0.469, 0.515] | 0.658 [0.646, 0.671] | 0.595 · 0.542 | 0.703 · 0.606 | 0.525 · 0.379 | 0.547 · 0.281 | 0.708 · 0.437 |
| **six-head small ResNet, SGD, UPGrad** | 0.607 [0.592, 0.621] | 0.493 [0.469, 0.526] | 0.679 [0.667, 0.691] | 0.648 · 0.547 | 0.684 · 0.617 | 0.484 · 0.422 | 0.529 · 0.184 | 0.695 · 0.425 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.556 · 0.507 | 0.522 · 0.540 | 0.470 · 0.117 |
| **six-head small ResNet, SGD, MGDA** | 0.535 · 0.384 | 0.509 · 0.524 | 0.583 · 0.172 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.576 · 0.489 | 0.458 · 0.528 | 0.500 · 0.109 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.497 · 0.494 | 0.449 · 0.511 | 0.480 · 0.094 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.525 · 0.455 | 0.452 · 0.509 | 0.484 · 0.137 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.536 · 0.493 | 0.427 · 0.542 | 0.484 · 0.092 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.459 · 0.466 | 0.435 · 0.541 | 0.574 · 0.174 |
| **six-head small ResNet, SGD, UPGrad** | 0.486 · 0.477 | 0.466 · 0.535 | 0.499 · 0.110 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.534 [0.524, 0.543] | 0.300 [0.286, 0.324] | 0.548 [0.536, 0.561] | 0.500 · 0.315 | 0.552 · 0.370 | 0.500 · 0.270 | 0.500 · 0.140 | 0.500 · 0.357 |
| **six-head small ResNet, SGD, MGDA** | 0.656 [0.637, 0.675] | 0.381 [0.360, 0.412] | 0.701 [0.681, 0.718] | 0.681 · 0.404 | 0.685 · 0.493 | 0.507 · 0.353 | 0.562 · 0.288 | 0.750 · 0.429 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.728 [0.711, 0.746] | 0.483 [0.464, 0.512] | 0.762 [0.746, 0.777] | 0.751 · 0.543 | 0.787 · 0.581 | 0.719 · 0.492 | 0.559 · 0.266 | 0.702 · 0.340 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.691 [0.676, 0.706] | 0.459 [0.443, 0.484] | 0.758 [0.747, 0.768] | 0.634 · 0.476 | 0.776 · 0.600 | 0.643 · 0.424 | 0.565 · 0.273 | 0.791 · 0.457 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.670 [0.649, 0.690] | 0.428 [0.403, 0.461] | 0.728 [0.710, 0.745] | 0.693 · 0.474 | 0.689 · 0.552 | 0.598 · 0.569 | 0.621 · 0.299 | 0.765 · 0.455 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.653 [0.640, 0.665] | 0.476 [0.455, 0.505] | 0.754 [0.742, 0.764] | 0.629 · 0.508 | 0.780 · 0.608 | 0.500 · 0.405 | 0.559 · 0.215 | 0.764 · 0.501 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.683 [0.670, 0.696] | 0.483 [0.465, 0.510] | 0.762 [0.754, 0.772] | 0.667 · 0.538 | 0.795 · 0.606 | 0.569 · 0.371 | 0.642 · 0.279 | 0.795 · 0.437 |
| **six-head small ResNet, SGD, UPGrad** | 0.588 [0.573, 0.603] | 0.317 [0.303, 0.337] | 0.637 [0.621, 0.654] | 0.576 · 0.434 | 0.642 · 0.388 | 0.429 · 0.311 | 0.510 · 0.119 | 0.775 · 0.424 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.556 · 0.507 | 0.259 · 0.004 | 0.522 · 0.540 | 0.470 · 0.117 |
| **six-head small ResNet, SGD, MGDA** | 0.535 · 0.384 | 0.418 · 0.012 | 0.509 · 0.524 | 0.583 · 0.172 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.576 · 0.489 | 0.496 · 0.004 | 0.458 · 0.528 | 0.500 · 0.109 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.497 · 0.494 | 0.424 · 0.005 | 0.449 · 0.511 | 0.480 · 0.094 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.525 · 0.455 | 0.418 · 0.005 | 0.452 · 0.509 | 0.484 · 0.137 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.536 · 0.493 | 0.488 · 0.004 | 0.427 · 0.542 | 0.484 · 0.092 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.459 · 0.466 | 0.498 · 0.013 | 0.435 · 0.541 | 0.574 · 0.174 |
| **six-head small ResNet, SGD, UPGrad** | 0.486 · 0.477 | 0.225 · 0.007 | 0.466 · 0.535 | 0.499 · 0.110 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.580 [0.568, 0.591] | 0.723 [0.711, 0.736] | 0.598 [0.584, 0.613] | 0.500 · 0.720 | 0.524 · 0.718 | 0.591 · 0.754 | 0.500 · 0.600 | 0.599 · 0.784 |
| **six-head small ResNet, SGD, MGDA** | 0.657 [0.640, 0.674] | 0.815 [0.798, 0.830] | 0.710 [0.694, 0.726] | 0.683 · 0.843 | 0.652 · 0.854 | 0.639 · 0.752 | 0.635 · 0.779 | 0.675 · 0.842 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.675 [0.660, 0.691] | 0.812 [0.805, 0.821] | 0.711 [0.700, 0.723] | 0.682 · 0.782 | 0.688 · 0.793 | 0.710 · 0.906 | 0.640 · 0.766 | 0.642 · 0.814 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.665 [0.649, 0.680] | 0.827 [0.816, 0.838] | 0.718 [0.705, 0.731] | 0.651 · 0.865 | 0.700 · 0.849 | 0.686 · 0.891 | 0.631 · 0.756 | 0.689 · 0.840 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.664 [0.649, 0.681] | 0.829 [0.819, 0.839] | 0.728 [0.714, 0.742] | 0.628 · 0.854 | 0.704 · 0.870 | 0.737 · 0.898 | 0.590 · 0.764 | 0.684 · 0.879 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.677 [0.663, 0.691] | 0.841 [0.834, 0.849] | 0.756 [0.746, 0.767] | 0.674 · 0.826 | 0.686 · 0.870 | 0.694 · 0.852 | 0.650 · 0.788 | 0.680 · 0.859 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.697 [0.683, 0.712] | 0.829 [0.816, 0.842] | 0.749 [0.735, 0.762] | 0.610 · 0.852 | 0.686 · 0.826 | 0.767 · 0.898 | 0.677 · 0.797 | 0.710 · 0.848 |
| **six-head small ResNet, SGD, UPGrad** | 0.693 [0.677, 0.708] | 0.850 [0.841, 0.859] | 0.747 [0.733, 0.761] | 0.650 · 0.860 | 0.679 · 0.873 | 0.709 · 0.901 | 0.688 · 0.790 | 0.709 · 0.856 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.549 · 0.584 | 0.653 · 0.982 | 0.571 · 0.423 | 0.510 · 0.704 |
| **six-head small ResNet, SGD, MGDA** | 0.498 · 0.577 | 0.561 · 0.964 | 0.532 · 0.402 | 0.490 · 0.678 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.505 · 0.579 | 0.488 · 0.939 | 0.516 · 0.377 | 0.512 · 0.689 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.507 · 0.568 | 0.574 · 0.970 | 0.490 · 0.339 | 0.461 · 0.664 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.483 · 0.563 | 0.520 · 0.955 | 0.531 · 0.428 | 0.564 · 0.729 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.466 · 0.514 | 0.488 · 0.939 | 0.508 · 0.406 | 0.485 · 0.737 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.499 · 0.539 | 0.496 · 0.955 | 0.534 · 0.410 | 0.560 · 0.685 |
| **six-head small ResNet, SGD, UPGrad** | 0.498 · 0.530 | 0.488 · 0.963 | 0.525 · 0.423 | 0.524 · 0.717 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.542 [0.532, 0.552] | 0.575 [0.562, 0.594] | 0.567 [0.551, 0.583] | 0.500 · 0.640 | 0.517 · 0.614 | 0.461 · 0.469 | 0.500 · 0.487 | 0.500 · 0.557 |
| **six-head small ResNet, SGD, MGDA** | 0.565 [0.545, 0.585] | 0.610 [0.585, 0.639] | 0.594 [0.572, 0.615] | 0.630 · 0.717 | 0.543 · 0.594 | 0.503 · 0.502 | 0.529 · 0.579 | 0.628 · 0.534 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.555 [0.536, 0.573] | 0.609 [0.593, 0.629] | 0.584 [0.567, 0.601] | 0.609 · 0.710 | 0.584 · 0.650 | 0.572 · 0.770 | 0.488 · 0.532 | 0.488 · 0.458 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.551 [0.532, 0.569] | 0.608 [0.586, 0.636] | 0.602 [0.584, 0.619] | 0.543 · 0.710 | 0.603 · 0.654 | 0.529 · 0.734 | 0.531 · 0.553 | 0.593 · 0.586 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.597 [0.578, 0.614] | 0.634 [0.612, 0.660] | 0.626 [0.609, 0.645] | 0.574 · 0.733 | 0.618 · 0.675 | 0.679 · 0.772 | 0.502 · 0.575 | 0.643 · 0.655 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.583 [0.565, 0.599] | 0.656 [0.635, 0.680] | 0.654 [0.640, 0.669] | 0.587 · 0.699 | 0.573 · 0.659 | 0.660 · 0.754 | 0.542 · 0.557 | 0.541 · 0.546 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.611 [0.594, 0.629] | 0.635 [0.613, 0.662] | 0.651 [0.634, 0.668] | 0.571 · 0.698 | 0.568 · 0.612 | 0.694 · 0.838 | 0.522 · 0.551 | 0.653 · 0.604 |
| **six-head small ResNet, SGD, UPGrad** | 0.580 [0.561, 0.599] | 0.644 [0.624, 0.668] | 0.629 [0.610, 0.648] | 0.575 · 0.692 | 0.587 · 0.651 | 0.599 · 0.770 | 0.535 · 0.586 | 0.561 · 0.605 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.549 · 0.584 | 0.571 · 0.423 | 0.510 · 0.704 |
| **six-head small ResNet, SGD, MGDA** | 0.498 · 0.577 | 0.532 · 0.402 | 0.490 · 0.678 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.505 · 0.579 | 0.516 · 0.377 | 0.512 · 0.689 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.507 · 0.568 | 0.490 · 0.339 | 0.461 · 0.664 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.483 · 0.563 | 0.531 · 0.428 | 0.564 · 0.729 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.466 · 0.514 | 0.508 · 0.406 | 0.485 · 0.737 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.499 · 0.539 | 0.534 · 0.410 | 0.560 · 0.685 |
| **six-head small ResNet, SGD, UPGrad** | 0.498 · 0.530 | 0.525 · 0.423 | 0.524 · 0.717 |
