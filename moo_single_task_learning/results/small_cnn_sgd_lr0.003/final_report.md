# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.003`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.884 [0.869, 0.898] | 0.934 [0.920, 0.949] | 0.975 [0.970, 0.980] | 0.620 · 0.668 | 0.950 · 0.969 | 0.990 · 0.999 | 0.940 · 0.966 | 0.920 · 0.959 |
| **six-head CNN, SGD, MGDA** | 0.887 [0.873, 0.901] | 0.953 [0.944, 0.961] | 0.981 [0.977, 0.984] | 0.605 · 0.648 | 0.925 · 0.990 | 0.995 · 1.000 | 0.945 · 0.963 | 0.965 · 1.000 |
| **six-head CNN, SGD, MGDA-GN** | 0.885 [0.869, 0.900] | 0.961 [0.954, 0.967] | 0.983 [0.980, 0.986] | 0.595 · 0.656 | 0.960 · 0.997 | 0.995 · 1.000 | 0.945 · 0.990 | 0.930 · 0.993 |
| **six-head CNN, SGD, MGDA-LN** | 0.845 [0.830, 0.860] | 0.915 [0.902, 0.929] | 0.959 [0.951, 0.966] | 0.470 · 0.577 | 0.970 · 0.996 | 0.990 · 1.000 | 0.935 · 0.980 | 0.860 · 0.937 |
| **six-head CNN, SGD, MGDA-LGN** | 0.900 [0.887, 0.913] | 0.955 [0.947, 0.963] | 0.981 [0.977, 0.984] | 0.620 · 0.641 | 0.985 · 1.000 | 0.995 · 1.000 | 0.960 · 0.991 | 0.940 · 0.970 |
| **six-head CNN, SGD, SVD-PGA** | 0.891 [0.878, 0.904] | 0.943 [0.933, 0.951] | 0.979 [0.976, 0.982] | 0.560 · 0.633 | 0.985 · 1.000 | 0.990 · 0.998 | 0.950 · 0.983 | 0.970 · 0.997 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.887 [0.873, 0.901] | 0.949 [0.941, 0.957] | 0.978 [0.974, 0.982] | 0.595 · 0.660 | 0.960 · 1.000 | 0.970 · 0.999 | 0.930 · 0.980 | 0.980 · 0.997 |
| **six-head CNN, SGD, UPGrad** | 0.909 [0.897, 0.920] | 0.962 [0.955, 0.968] | 0.982 [0.979, 0.984] | 0.660 · 0.661 | 0.980 · 0.991 | 0.995 · 1.000 | 0.955 · 0.989 | 0.955 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.621 [0.608, 0.634] | 0.505 [0.480, 0.535] | 0.683 [0.670, 0.695] | 0.684 · 0.575 | 0.697 · 0.614 | 0.484 · 0.381 | 0.558 · 0.241 | 0.702 · 0.453 |
| **six-head CNN, SGD, MGDA** | 0.577 [0.557, 0.598] | 0.439 [0.416, 0.466] | 0.621 [0.606, 0.636] | 0.417 · 0.322 | 0.701 · 0.645 | 0.546 · 0.470 | 0.565 · 0.308 | 0.633 · 0.446 |
| **six-head CNN, SGD, MGDA-GN** | 0.619 [0.604, 0.635] | 0.451 [0.433, 0.476] | 0.662 [0.648, 0.676] | 0.539 · 0.481 | 0.709 · 0.624 | 0.558 · 0.445 | 0.519 · 0.211 | 0.713 · 0.455 |
| **six-head CNN, SGD, MGDA-LN** | 0.625 [0.608, 0.641] | 0.522 [0.497, 0.550] | 0.688 [0.675, 0.702] | 0.663 · 0.560 | 0.701 · 0.657 | 0.470 · 0.350 | 0.501 · 0.182 | 0.693 · 0.384 |
| **six-head CNN, SGD, MGDA-LGN** | 0.608 [0.588, 0.628] | 0.433 [0.411, 0.469] | 0.654 [0.633, 0.674] | 0.539 · 0.482 | 0.709 · 0.577 | 0.482 · 0.475 | 0.526 · 0.238 | 0.686 · 0.418 |
| **six-head CNN, SGD, SVD-PGA** | 0.632 [0.615, 0.649] | 0.432 [0.412, 0.465] | 0.641 [0.623, 0.659] | 0.493 · 0.481 | 0.709 · 0.611 | 0.674 · 0.444 | 0.540 · 0.240 | 0.688 · 0.481 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.651 [0.632, 0.670] | 0.487 [0.456, 0.526] | 0.687 [0.666, 0.707] | 0.589 · 0.532 | 0.709 · 0.619 | 0.665 · 0.530 | 0.536 · 0.240 | 0.690 · 0.488 |
| **six-head CNN, SGD, UPGrad** | 0.666 [0.652, 0.679] | 0.504 [0.485, 0.526] | 0.689 [0.677, 0.701] | 0.669 · 0.617 | 0.701 · 0.607 | 0.651 · 0.575 | 0.555 · 0.274 | 0.704 · 0.438 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.489 · 0.488 | 0.454 · 0.555 | 0.493 · 0.107 |
| **six-head CNN, SGD, MGDA** | 0.498 · 0.440 | 0.452 · 0.540 | 0.511 · 0.116 |
| **six-head CNN, SGD, MGDA-GN** | 0.511 · 0.456 | 0.466 · 0.474 | 0.514 · 0.159 |
| **six-head CNN, SGD, MGDA-LN** | 0.483 · 0.522 | 0.534 · 0.563 | 0.510 · 0.137 |
| **six-head CNN, SGD, MGDA-LGN** | 0.529 · 0.498 | 0.469 · 0.454 | 0.505 · 0.126 |
| **six-head CNN, SGD, SVD-PGA** | 0.497 · 0.394 | 0.485 · 0.472 | 0.552 · 0.137 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.513 · 0.467 | 0.519 · 0.528 | 0.532 · 0.169 |
| **six-head CNN, SGD, UPGrad** | 0.577 · 0.544 | 0.479 · 0.548 | 0.491 · 0.122 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.691 [0.678, 0.703] | 0.492 [0.466, 0.521] | 0.762 [0.750, 0.772] | 0.769 · 0.567 | 0.791 · 0.612 | 0.508 · 0.333 | 0.645 · 0.233 | 0.758 · 0.446 |
| **six-head CNN, SGD, MGDA** | 0.635 [0.615, 0.655] | 0.397 [0.375, 0.425] | 0.693 [0.680, 0.705] | 0.437 · 0.241 | 0.791 · 0.632 | 0.601 · 0.464 | 0.645 · 0.297 | 0.682 · 0.442 |
| **six-head CNN, SGD, MGDA-GN** | 0.701 [0.686, 0.718] | 0.435 [0.416, 0.462] | 0.742 [0.730, 0.755] | 0.649 · 0.444 | 0.799 · 0.611 | 0.615 · 0.437 | 0.597 · 0.200 | 0.798 · 0.450 |
| **six-head CNN, SGD, MGDA-LN** | 0.687 [0.670, 0.703] | 0.499 [0.474, 0.527] | 0.747 [0.736, 0.758] | 0.744 · 0.541 | 0.780 · 0.644 | 0.510 · 0.348 | 0.547 · 0.171 | 0.770 · 0.379 |
| **six-head CNN, SGD, MGDA-LGN** | 0.674 [0.655, 0.692] | 0.406 [0.383, 0.442] | 0.715 [0.698, 0.732] | 0.628 · 0.446 | 0.788 · 0.563 | 0.524 · 0.453 | 0.581 · 0.223 | 0.772 · 0.411 |
| **six-head CNN, SGD, SVD-PGA** | 0.716 [0.698, 0.733] | 0.417 [0.395, 0.449] | 0.727 [0.714, 0.742] | 0.587 · 0.418 | 0.795 · 0.598 | 0.746 · 0.437 | 0.627 · 0.227 | 0.770 · 0.477 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.735 [0.718, 0.753] | 0.476 [0.445, 0.514] | 0.764 [0.750, 0.779] | 0.706 · 0.521 | 0.799 · 0.605 | 0.728 · 0.520 | 0.608 · 0.226 | 0.775 · 0.484 |
| **six-head CNN, SGD, UPGrad** | 0.727 [0.714, 0.740] | 0.489 [0.472, 0.511] | 0.758 [0.749, 0.768] | 0.711 · 0.598 | 0.791 · 0.602 | 0.675 · 0.565 | 0.617 · 0.269 | 0.791 · 0.435 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.489 · 0.488 | 0.470 · 0.013 | 0.454 · 0.555 | 0.493 · 0.107 |
| **six-head CNN, SGD, MGDA** | 0.498 · 0.440 | 0.434 · 0.004 | 0.452 · 0.540 | 0.511 · 0.116 |
| **six-head CNN, SGD, MGDA-GN** | 0.511 · 0.456 | 0.478 · 0.004 | 0.466 · 0.474 | 0.514 · 0.159 |
| **six-head CNN, SGD, MGDA-LN** | 0.483 · 0.522 | 0.488 · 0.005 | 0.534 · 0.563 | 0.510 · 0.137 |
| **six-head CNN, SGD, MGDA-LGN** | 0.529 · 0.498 | 0.460 · 0.005 | 0.469 · 0.454 | 0.505 · 0.126 |
| **six-head CNN, SGD, SVD-PGA** | 0.497 · 0.394 | 0.458 · 0.006 | 0.485 · 0.472 | 0.552 · 0.137 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.513 · 0.467 | 0.496 · 0.005 | 0.519 · 0.528 | 0.532 · 0.169 |
| **six-head CNN, SGD, UPGrad** | 0.577 · 0.544 | 0.468 · 0.005 | 0.479 · 0.548 | 0.491 · 0.122 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.702 [0.687, 0.715] | 0.852 [0.845, 0.859] | 0.762 [0.751, 0.773] | 0.660 · 0.839 | 0.665 · 0.862 | 0.780 · 0.910 | 0.658 · 0.775 | 0.734 · 0.883 |
| **six-head CNN, SGD, MGDA** | 0.699 [0.689, 0.709] | 0.848 [0.840, 0.857] | 0.768 [0.758, 0.777] | 0.635 · 0.812 | 0.684 · 0.853 | 0.773 · 0.911 | 0.660 · 0.779 | 0.728 · 0.874 |
| **six-head CNN, SGD, MGDA-GN** | 0.685 [0.673, 0.697] | 0.847 [0.838, 0.856] | 0.761 [0.750, 0.771] | 0.674 · 0.835 | 0.680 · 0.868 | 0.772 · 0.912 | 0.675 · 0.780 | 0.654 · 0.870 |
| **six-head CNN, SGD, MGDA-LN** | 0.658 [0.642, 0.674] | 0.812 [0.803, 0.823] | 0.725 [0.711, 0.739] | 0.634 · 0.807 | 0.668 · 0.853 | 0.690 · 0.879 | 0.650 · 0.759 | 0.631 · 0.738 |
| **six-head CNN, SGD, MGDA-LGN** | 0.706 [0.695, 0.716] | 0.851 [0.844, 0.860] | 0.766 [0.756, 0.777] | 0.688 · 0.833 | 0.677 · 0.876 | 0.753 · 0.906 | 0.667 · 0.781 | 0.755 · 0.881 |
| **six-head CNN, SGD, SVD-PGA** | 0.683 [0.668, 0.698] | 0.842 [0.833, 0.851] | 0.754 [0.743, 0.765] | 0.663 · 0.823 | 0.672 · 0.837 | 0.753 · 0.907 | 0.681 · 0.796 | 0.665 · 0.873 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.670 [0.657, 0.683] | 0.838 [0.827, 0.849] | 0.756 [0.745, 0.767] | 0.677 · 0.840 | 0.633 · 0.831 | 0.745 · 0.908 | 0.660 · 0.792 | 0.656 · 0.866 |
| **six-head CNN, SGD, UPGrad** | 0.702 [0.692, 0.712] | 0.848 [0.841, 0.855] | 0.751 [0.741, 0.759] | 0.654 · 0.856 | 0.688 · 0.869 | 0.757 · 0.906 | 0.671 · 0.765 | 0.739 · 0.870 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.512 · 0.572 | 0.547 · 0.960 | 0.519 · 0.390 | 0.513 · 0.706 |
| **six-head CNN, SGD, MGDA** | 0.491 · 0.567 | 0.500 · 0.957 | 0.549 · 0.510 | 0.498 · 0.683 |
| **six-head CNN, SGD, MGDA-GN** | 0.458 · 0.548 | 0.494 · 0.957 | 0.502 · 0.417 | 0.518 · 0.726 |
| **six-head CNN, SGD, MGDA-LN** | 0.491 · 0.533 | 0.536 · 0.941 | 0.489 · 0.384 | 0.512 · 0.718 |
| **six-head CNN, SGD, MGDA-LGN** | 0.510 · 0.584 | 0.494 · 0.954 | 0.522 · 0.441 | 0.506 · 0.688 |
| **six-head CNN, SGD, SVD-PGA** | 0.469 · 0.552 | 0.539 · 0.958 | 0.504 · 0.420 | 0.532 · 0.718 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.461 · 0.538 | 0.543 · 0.951 | 0.516 · 0.430 | 0.486 · 0.710 |
| **six-head CNN, SGD, UPGrad** | 0.493 · 0.511 | 0.498 · 0.956 | 0.519 · 0.374 | 0.506 · 0.693 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.612 [0.595, 0.628] | 0.653 [0.637, 0.672] | 0.652 [0.635, 0.669] | 0.600 · 0.694 | 0.558 · 0.638 | 0.704 · 0.788 | 0.533 · 0.550 | 0.644 · 0.635 |
| **six-head CNN, SGD, MGDA** | 0.607 [0.596, 0.619] | 0.653 [0.636, 0.677] | 0.667 [0.654, 0.681] | 0.566 · 0.703 | 0.578 · 0.650 | 0.696 · 0.802 | 0.548 · 0.548 | 0.626 · 0.587 |
| **six-head CNN, SGD, MGDA-GN** | 0.594 [0.580, 0.608] | 0.664 [0.643, 0.690] | 0.659 [0.646, 0.672] | 0.602 · 0.736 | 0.571 · 0.668 | 0.691 · 0.787 | 0.561 · 0.562 | 0.578 · 0.671 |
| **six-head CNN, SGD, MGDA-LN** | 0.574 [0.556, 0.591] | 0.642 [0.624, 0.661] | 0.636 [0.617, 0.652] | 0.555 · 0.733 | 0.578 · 0.627 | 0.579 · 0.668 | 0.501 · 0.533 | 0.652 · 0.645 |
| **six-head CNN, SGD, MGDA-LGN** | 0.612 [0.599, 0.625] | 0.655 [0.633, 0.681] | 0.661 [0.644, 0.676] | 0.616 · 0.736 | 0.571 · 0.665 | 0.665 · 0.782 | 0.562 · 0.543 | 0.659 · 0.594 |
| **six-head CNN, SGD, SVD-PGA** | 0.592 [0.575, 0.608] | 0.660 [0.640, 0.682] | 0.657 [0.643, 0.672] | 0.589 · 0.734 | 0.578 · 0.632 | 0.665 · 0.796 | 0.552 · 0.574 | 0.602 · 0.659 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.588 [0.572, 0.603] | 0.655 [0.636, 0.679] | 0.655 [0.641, 0.669] | 0.608 · 0.737 | 0.589 · 0.606 | 0.647 · 0.779 | 0.541 · 0.570 | 0.585 · 0.673 |
| **six-head CNN, SGD, UPGrad** | 0.606 [0.593, 0.619] | 0.640 [0.625, 0.659] | 0.629 [0.616, 0.642] | 0.575 · 0.723 | 0.584 · 0.643 | 0.671 · 0.784 | 0.562 · 0.517 | 0.639 · 0.574 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.512 · 0.572 | 0.519 · 0.390 | 0.513 · 0.706 |
| **six-head CNN, SGD, MGDA** | 0.491 · 0.567 | 0.549 · 0.510 | 0.498 · 0.683 |
| **six-head CNN, SGD, MGDA-GN** | 0.458 · 0.548 | 0.502 · 0.417 | 0.518 · 0.726 |
| **six-head CNN, SGD, MGDA-LN** | 0.491 · 0.533 | 0.489 · 0.384 | 0.512 · 0.718 |
| **six-head CNN, SGD, MGDA-LGN** | 0.510 · 0.584 | 0.522 · 0.441 | 0.506 · 0.688 |
| **six-head CNN, SGD, SVD-PGA** | 0.469 · 0.552 | 0.504 · 0.420 | 0.532 · 0.718 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.461 · 0.538 | 0.516 · 0.430 | 0.486 · 0.710 |
| **six-head CNN, SGD, UPGrad** | 0.493 · 0.511 | 0.519 · 0.374 | 0.506 · 0.693 |
