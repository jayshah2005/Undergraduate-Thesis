# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.0001`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2
- six-head CNN, AdamW, UPGrad: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.879 [0.867, 0.891] | 0.947 [0.937, 0.957] | 0.977 [0.972, 0.981] | 0.530 · 0.654 | 0.975 · 0.988 | 0.995 · 0.988 | 0.965 · 0.990 | 0.930 · 0.985 |
| **six-head CNN, AdamW, MGDA** | 0.827 [0.810, 0.843] | 0.819 [0.800, 0.838] | 0.929 [0.921, 0.936] | 0.570 · 0.610 | 0.935 · 0.973 | 0.990 · 0.998 | 0.880 · 0.891 | 0.760 · 0.883 |
| **six-head CNN, AdamW, MGDA-GN** | 0.812 [0.799, 0.824] | 0.920 [0.907, 0.931] | 0.965 [0.960, 0.970] | 0.465 · 0.724 | 0.955 · 0.974 | 0.995 · 1.000 | 0.980 · 0.998 | 0.665 · 0.930 |
| **six-head CNN, AdamW, MGDA-LN** | 0.804 [0.791, 0.816] | 0.929 [0.915, 0.942] | 0.970 [0.964, 0.975] | 0.250 · 0.489 | 0.965 · 0.994 | 0.975 · 0.999 | 0.925 · 0.955 | 0.910 · 0.992 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.772 [0.754, 0.788] | 0.848 [0.831, 0.867] | 0.931 [0.923, 0.939] | 0.445 · 0.546 | 0.910 · 0.977 | 0.975 · 0.992 | 0.925 · 0.960 | 0.605 · 0.770 |
| **six-head CNN, AdamW, SVD-PGA** | 0.759 [0.744, 0.774] | 0.854 [0.842, 0.867] | 0.921 [0.913, 0.929] | 0.550 · 0.664 | 0.825 · 0.934 | 0.954 · 0.985 | 0.965 · 0.978 | 0.500 · 0.682 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.705 [0.688, 0.723] | 0.838 [0.826, 0.850] | 0.910 [0.903, 0.918] | 0.385 · 0.616 | 0.960 · 0.999 | 0.890 · 0.980 | 0.570 · 0.684 | 0.725 · 0.877 |
| **six-head CNN, AdamW, UPGrad** | 0.873 [0.860, 0.886] | 0.946 [0.933, 0.958] | 0.980 [0.975, 0.984] | 0.605 · 0.665 | 0.955 · 0.972 | 0.995 · 0.996 | 0.845 · 0.968 | 0.965 · 0.979 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.619 [0.605, 0.635] | 0.493 [0.469, 0.524] | 0.653 [0.641, 0.666] | 0.509 · 0.607 | 0.703 · 0.649 | 0.613 · 0.408 | 0.529 · 0.229 | 0.708 · 0.438 |
| **six-head CNN, AdamW, MGDA** | 0.561 [0.544, 0.577] | 0.462 [0.442, 0.493] | 0.641 [0.624, 0.657] | 0.506 · 0.453 | 0.620 · 0.629 | 0.500 · 0.536 | 0.536 · 0.201 | 0.620 · 0.380 |
| **six-head CNN, AdamW, MGDA-GN** | 0.619 [0.604, 0.634] | 0.485 [0.466, 0.509] | 0.665 [0.649, 0.680] | 0.636 · 0.575 | 0.701 · 0.631 | 0.500 · 0.474 | 0.545 · 0.199 | 0.665 · 0.409 |
| **six-head CNN, AdamW, MGDA-LN** | 0.594 [0.577, 0.609] | 0.469 [0.445, 0.503] | 0.644 [0.627, 0.661] | 0.601 · 0.529 | 0.701 · 0.636 | 0.514 · 0.484 | 0.529 · 0.191 | 0.661 · 0.382 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.609 [0.593, 0.625] | 0.506 [0.479, 0.534] | 0.666 [0.648, 0.683] | 0.656 · 0.571 | 0.579 · 0.650 | 0.541 · 0.438 | 0.517 · 0.256 | 0.588 · 0.413 |
| **six-head CNN, AdamW, SVD-PGA** | 0.616 [0.601, 0.632] | 0.476 [0.461, 0.495] | 0.641 [0.628, 0.655] | 0.669 · 0.566 | 0.672 · 0.636 | 0.505 · 0.457 | 0.506 · 0.239 | 0.650 · 0.419 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.647 [0.628, 0.666] | 0.509 [0.483, 0.538] | 0.688 [0.674, 0.702] | 0.697 · 0.579 | 0.701 · 0.627 | 0.644 · 0.470 | 0.533 · 0.274 | 0.652 · 0.471 |
| **six-head CNN, AdamW, UPGrad** | 0.642 [0.627, 0.657] | 0.478 [0.453, 0.507] | 0.668 [0.655, 0.682] | 0.644 · 0.572 | 0.701 · 0.634 | 0.553 · 0.419 | 0.520 · 0.235 | 0.681 · 0.433 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.504 · 0.498 | 0.450 · 0.545 | 0.526 · 0.166 |
| **six-head CNN, AdamW, MGDA** | 0.458 · 0.436 | 0.489 · 0.533 | 0.549 · 0.175 |
| **six-head CNN, AdamW, MGDA-GN** | 0.569 · 0.496 | 0.446 · 0.549 | 0.484 · 0.109 |
| **six-head CNN, AdamW, MGDA-LN** | 0.509 · 0.423 | 0.415 · 0.531 | 0.519 · 0.106 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.506 · 0.463 | 0.526 · 0.601 | 0.510 · 0.125 |
| **six-head CNN, AdamW, SVD-PGA** | 0.496 · 0.420 | 0.543 · 0.549 | 0.472 · 0.099 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.531 · 0.567 | 0.478 · 0.559 | 0.484 · 0.116 |
| **six-head CNN, AdamW, UPGrad** | 0.575 · 0.457 | 0.436 · 0.522 | 0.514 · 0.133 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.713 [0.698, 0.727] | 0.476 [0.451, 0.511] | 0.738 [0.727, 0.749] | 0.682 · 0.606 | 0.786 · 0.640 | 0.683 · 0.397 | 0.625 · 0.225 | 0.766 · 0.393 |
| **six-head CNN, AdamW, MGDA** | 0.593 [0.577, 0.607] | 0.407 [0.386, 0.437] | 0.701 [0.686, 0.714] | 0.504 · 0.369 | 0.638 · 0.590 | 0.500 · 0.532 | 0.608 · 0.199 | 0.684 · 0.377 |
| **six-head CNN, AdamW, MGDA-GN** | 0.648 [0.634, 0.663] | 0.416 [0.397, 0.438] | 0.692 [0.678, 0.705] | 0.733 · 0.565 | 0.773 · 0.605 | 0.500 · 0.469 | 0.468 · 0.112 | 0.751 · 0.402 |
| **six-head CNN, AdamW, MGDA-LN** | 0.671 [0.657, 0.685] | 0.451 [0.427, 0.484] | 0.723 [0.710, 0.737] | 0.706 · 0.510 | 0.791 · 0.625 | 0.521 · 0.481 | 0.625 · 0.175 | 0.743 · 0.378 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.666 [0.651, 0.680] | 0.483 [0.456, 0.510] | 0.732 [0.715, 0.749] | 0.745 · 0.562 | 0.642 · 0.643 | 0.588 · 0.378 | 0.559 · 0.253 | 0.651 · 0.405 |
| **six-head CNN, AdamW, SVD-PGA** | 0.673 [0.658, 0.686] | 0.452 [0.436, 0.472] | 0.714 [0.702, 0.727] | 0.751 · 0.553 | 0.717 · 0.616 | 0.512 · 0.330 | 0.556 · 0.236 | 0.751 · 0.419 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.712 [0.694, 0.729] | 0.493 [0.468, 0.522] | 0.756 [0.743, 0.769] | 0.784 · 0.571 | 0.791 · 0.612 | 0.706 · 0.460 | 0.587 · 0.262 | 0.683 · 0.454 |
| **six-head CNN, AdamW, UPGrad** | 0.718 [0.704, 0.732] | 0.469 [0.446, 0.497] | 0.758 [0.746, 0.769] | 0.752 · 0.567 | 0.791 · 0.629 | 0.611 · 0.415 | 0.571 · 0.225 | 0.769 · 0.433 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.504 · 0.498 | 0.480 · 0.005 | 0.450 · 0.545 | 0.526 · 0.166 |
| **six-head CNN, AdamW, MGDA** | 0.458 · 0.436 | 0.376 · 0.005 | 0.489 · 0.533 | 0.549 · 0.175 |
| **six-head CNN, AdamW, MGDA-GN** | 0.569 · 0.496 | 0.384 · 0.006 | 0.446 · 0.549 | 0.484 · 0.109 |
| **six-head CNN, AdamW, MGDA-LN** | 0.509 · 0.423 | 0.480 · 0.004 | 0.415 · 0.531 | 0.519 · 0.106 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.506 · 0.463 | 0.450 · 0.016 | 0.526 · 0.601 | 0.510 · 0.125 |
| **six-head CNN, AdamW, SVD-PGA** | 0.496 · 0.420 | 0.460 · 0.009 | 0.543 · 0.549 | 0.472 · 0.099 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.531 · 0.567 | 0.436 · 0.004 | 0.478 · 0.559 | 0.484 · 0.116 |
| **six-head CNN, AdamW, UPGrad** | 0.575 · 0.457 | 0.496 · 0.004 | 0.436 · 0.522 | 0.514 · 0.133 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.655 [0.642, 0.669] | 0.834 [0.824, 0.846] | 0.741 [0.730, 0.752] | 0.676 · 0.813 | 0.694 · 0.866 | 0.765 · 0.908 | 0.658 · 0.786 | 0.537 · 0.817 |
| **six-head CNN, AdamW, MGDA** | 0.686 [0.673, 0.698] | 0.816 [0.804, 0.829] | 0.718 [0.705, 0.732] | 0.654 · 0.844 | 0.674 · 0.852 | 0.759 · 0.884 | 0.671 · 0.767 | 0.689 · 0.750 |
| **six-head CNN, AdamW, MGDA-GN** | 0.693 [0.679, 0.707] | 0.854 [0.847, 0.861] | 0.743 [0.732, 0.753] | 0.660 · 0.869 | 0.668 · 0.852 | 0.771 · 0.916 | 0.656 · 0.822 | 0.733 · 0.873 |
| **six-head CNN, AdamW, MGDA-LN** | 0.705 [0.691, 0.719] | 0.845 [0.837, 0.854] | 0.755 [0.744, 0.764] | 0.621 · 0.802 | 0.692 · 0.847 | 0.786 · 0.888 | 0.694 · 0.805 | 0.680 · 0.861 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.664 [0.646, 0.682] | 0.829 [0.817, 0.841] | 0.739 [0.723, 0.754] | 0.662 · 0.870 | 0.658 · 0.861 | 0.701 · 0.900 | 0.617 · 0.751 | 0.673 · 0.803 |
| **six-head CNN, AdamW, SVD-PGA** | 0.687 [0.672, 0.701] | 0.839 [0.827, 0.850] | 0.748 [0.734, 0.760] | 0.647 · 0.795 | 0.634 · 0.855 | 0.759 · 0.890 | 0.665 · 0.808 | 0.706 · 0.865 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.684 [0.671, 0.698] | 0.841 [0.833, 0.849] | 0.731 [0.719, 0.743] | 0.648 · 0.832 | 0.688 · 0.864 | 0.691 · 0.857 | 0.660 · 0.784 | 0.724 · 0.875 |
| **six-head CNN, AdamW, UPGrad** | 0.709 [0.696, 0.723] | 0.846 [0.838, 0.855] | 0.758 [0.748, 0.769] | 0.702 · 0.862 | 0.684 · 0.866 | 0.776 · 0.911 | 0.671 · 0.781 | 0.715 · 0.879 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.484 · 0.560 | 0.496 · 0.950 | 0.451 · 0.349 | 0.530 · 0.720 |
| **six-head CNN, AdamW, MGDA** | 0.492 · 0.523 | 0.537 · 0.955 | 0.519 · 0.392 | 0.537 · 0.718 |
| **six-head CNN, AdamW, MGDA-GN** | 0.500 · 0.550 | 0.537 · 0.980 | 0.508 · 0.345 | 0.504 · 0.716 |
| **six-head CNN, AdamW, MGDA-LN** | 0.547 · 0.594 | 0.498 · 0.955 | 0.523 · 0.374 | 0.530 · 0.712 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.523 · 0.564 | 0.485 · 0.954 | 0.511 · 0.418 | 0.477 · 0.661 |
| **six-head CNN, AdamW, SVD-PGA** | 0.501 · 0.564 | 0.494 · 0.967 | 0.521 · 0.355 | 0.530 · 0.675 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.496 · 0.561 | 0.494 · 0.976 | 0.516 · 0.362 | 0.469 · 0.665 |
| **six-head CNN, AdamW, UPGrad** | 0.529 · 0.584 | 0.498 · 0.954 | 0.519 · 0.388 | 0.523 · 0.667 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.559 [0.543, 0.576] | 0.637 [0.615, 0.664] | 0.623 [0.607, 0.638] | 0.591 · 0.711 | 0.586 · 0.633 | 0.690 · 0.749 | 0.511 · 0.575 | 0.490 · 0.582 |
| **six-head CNN, AdamW, MGDA** | 0.592 [0.575, 0.607] | 0.618 [0.595, 0.642] | 0.605 [0.587, 0.621] | 0.575 · 0.721 | 0.579 · 0.629 | 0.662 · 0.732 | 0.515 · 0.534 | 0.660 · 0.593 |
| **six-head CNN, AdamW, MGDA-GN** | 0.599 [0.583, 0.616] | 0.646 [0.625, 0.671] | 0.622 [0.608, 0.636] | 0.587 · 0.740 | 0.551 · 0.633 | 0.681 · 0.779 | 0.549 · 0.591 | 0.655 · 0.618 |
| **six-head CNN, AdamW, MGDA-LN** | 0.621 [0.602, 0.638] | 0.658 [0.639, 0.679] | 0.648 [0.633, 0.662] | 0.587 · 0.702 | 0.590 · 0.652 | 0.725 · 0.786 | 0.565 · 0.581 | 0.555 · 0.574 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.579 [0.558, 0.601] | 0.617 [0.593, 0.648] | 0.633 [0.611, 0.653] | 0.638 · 0.753 | 0.539 · 0.582 | 0.593 · 0.732 | 0.470 · 0.520 | 0.641 · 0.553 |
| **six-head CNN, AdamW, SVD-PGA** | 0.606 [0.588, 0.623] | 0.628 [0.606, 0.655] | 0.641 [0.622, 0.659] | 0.580 · 0.688 | 0.596 · 0.628 | 0.687 · 0.764 | 0.523 · 0.572 | 0.612 · 0.566 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.571 [0.553, 0.588] | 0.618 [0.598, 0.642] | 0.608 [0.589, 0.624] | 0.571 · 0.692 | 0.584 · 0.658 | 0.547 · 0.626 | 0.525 · 0.546 | 0.618 · 0.609 |
| **six-head CNN, AdamW, UPGrad** | 0.621 [0.604, 0.638] | 0.636 [0.616, 0.661] | 0.648 [0.633, 0.662] | 0.648 · 0.729 | 0.578 · 0.645 | 0.692 · 0.776 | 0.546 · 0.559 | 0.637 · 0.620 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.484 · 0.560 | 0.451 · 0.349 | 0.530 · 0.720 |
| **six-head CNN, AdamW, MGDA** | 0.492 · 0.523 | 0.519 · 0.392 | 0.537 · 0.718 |
| **six-head CNN, AdamW, MGDA-GN** | 0.500 · 0.550 | 0.508 · 0.345 | 0.504 · 0.716 |
| **six-head CNN, AdamW, MGDA-LN** | 0.547 · 0.594 | 0.523 · 0.374 | 0.530 · 0.712 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.523 · 0.564 | 0.511 · 0.418 | 0.477 · 0.661 |
| **six-head CNN, AdamW, SVD-PGA** | 0.501 · 0.564 | 0.521 · 0.355 | 0.530 · 0.675 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.496 · 0.561 | 0.516 · 0.362 | 0.469 · 0.665 |
| **six-head CNN, AdamW, UPGrad** | 0.529 · 0.584 | 0.519 · 0.388 | 0.523 · 0.667 |
