# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.894 [0.880, 0.907] | 0.913 [0.898, 0.930] | 0.971 [0.965, 0.976] | 0.630 · 0.681 | 0.970 · 0.989 | 0.990 · 1.000 | 0.930 · 0.960 | 0.950 · 0.986 |
| **six-head CNN, SGD, MGDA** | 0.831 [0.815, 0.847] | 0.894 [0.882, 0.905] | 0.945 [0.938, 0.951] | 0.525 · 0.555 | 0.875 · 0.981 | 0.990 · 1.000 | 0.870 · 0.920 | 0.895 · 0.995 |
| **six-head CNN, SGD, MGDA-GN** | 0.865 [0.849, 0.881] | 0.949 [0.941, 0.957] | 0.978 [0.974, 0.982] | 0.540 · 0.640 | 0.950 · 0.999 | 0.975 · 0.998 | 0.960 · 0.980 | 0.900 · 0.997 |
| **six-head CNN, SGD, MGDA-LN** | 0.852 [0.836, 0.867] | 0.920 [0.908, 0.931] | 0.957 [0.951, 0.964] | 0.560 · 0.606 | 0.935 · 0.977 | 0.995 · 1.000 | 0.900 · 0.923 | 0.870 · 0.994 |
| **six-head CNN, SGD, MGDA-LGN** | 0.861 [0.843, 0.878] | 0.913 [0.898, 0.929] | 0.964 [0.957, 0.970] | 0.600 · 0.660 | 0.940 · 0.988 | 0.985 · 0.999 | 0.945 · 0.976 | 0.835 · 0.911 |
| **six-head CNN, SGD, SVD-PGA** | 0.871 [0.855, 0.887] | 0.939 [0.929, 0.947] | 0.972 [0.966, 0.976] | 0.620 · 0.647 | 0.945 · 0.989 | 0.960 · 0.996 | 0.850 · 0.932 | 0.980 · 0.994 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.865 [0.853, 0.877] | 0.951 [0.944, 0.957] | 0.977 [0.973, 0.981] | 0.485 · 0.621 | 0.925 · 0.992 | 0.970 · 0.999 | 0.980 · 0.997 | 0.965 · 0.998 |
| **six-head CNN, SGD, UPGrad** | 0.879 [0.866, 0.892] | 0.953 [0.945, 0.961] | 0.979 [0.976, 0.983] | 0.500 · 0.667 | 0.965 · 0.999 | 1.000 · 1.000 | 0.965 · 0.982 | 0.965 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.662 [0.650, 0.672] | 0.489 [0.467, 0.517] | 0.685 [0.669, 0.699] | 0.680 · 0.584 | 0.701 · 0.598 | 0.672 · 0.580 | 0.554 · 0.276 | 0.708 · 0.397 |
| **six-head CNN, SGD, MGDA** | 0.546 [0.524, 0.569] | 0.452 [0.430, 0.477] | 0.628 [0.614, 0.643] | 0.391 · 0.315 | 0.626 · 0.660 | 0.505 · 0.554 | 0.569 · 0.188 | 0.698 · 0.467 |
| **six-head CNN, SGD, MGDA-GN** | 0.615 [0.596, 0.634] | 0.471 [0.449, 0.498] | 0.661 [0.645, 0.675] | 0.605 · 0.561 | 0.701 · 0.621 | 0.481 · 0.336 | 0.550 · 0.232 | 0.710 · 0.461 |
| **six-head CNN, SGD, MGDA-LN** | 0.593 [0.575, 0.611] | 0.471 [0.455, 0.494] | 0.660 [0.644, 0.675] | 0.596 · 0.519 | 0.701 · 0.629 | 0.468 · 0.411 | 0.498 · 0.225 | 0.691 · 0.427 |
| **six-head CNN, SGD, MGDA-LGN** | 0.575 [0.554, 0.594] | 0.452 [0.435, 0.478] | 0.642 [0.626, 0.659] | 0.558 · 0.489 | 0.701 · 0.590 | 0.432 · 0.347 | 0.416 · 0.226 | 0.669 · 0.434 |
| **six-head CNN, SGD, SVD-PGA** | 0.637 [0.621, 0.652] | 0.490 [0.463, 0.522] | 0.683 [0.668, 0.696] | 0.655 · 0.607 | 0.701 · 0.644 | 0.551 · 0.481 | 0.578 · 0.210 | 0.708 · 0.431 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.659 [0.639, 0.680] | 0.501 [0.476, 0.528] | 0.692 [0.676, 0.707] | 0.543 · 0.557 | 0.709 · 0.611 | 0.659 · 0.543 | 0.603 · 0.302 | 0.713 · 0.434 |
| **six-head CNN, SGD, UPGrad** | 0.633 [0.620, 0.647] | 0.492 [0.470, 0.521] | 0.674 [0.658, 0.689] | 0.666 · 0.569 | 0.701 · 0.634 | 0.548 · 0.424 | 0.556 · 0.249 | 0.697 · 0.413 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.509 · 0.459 | 0.503 · 0.533 | 0.515 · 0.136 |
| **six-head CNN, SGD, MGDA** | 0.444 · 0.413 | 0.479 · 0.567 | 0.541 · 0.140 |
| **six-head CNN, SGD, MGDA-GN** | 0.516 · 0.475 | 0.461 · 0.510 | 0.525 · 0.104 |
| **six-head CNN, SGD, MGDA-LN** | 0.467 · 0.409 | 0.425 · 0.529 | 0.479 · 0.118 |
| **six-head CNN, SGD, MGDA-LGN** | 0.528 · 0.488 | 0.410 · 0.486 | 0.507 · 0.110 |
| **six-head CNN, SGD, SVD-PGA** | 0.507 · 0.491 | 0.462 · 0.528 | 0.496 · 0.136 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.582 · 0.458 | 0.515 · 0.556 | 0.546 · 0.156 |
| **six-head CNN, SGD, UPGrad** | 0.499 · 0.482 | 0.470 · 0.532 | 0.496 · 0.104 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.735 [0.723, 0.744] | 0.476 [0.452, 0.505] | 0.758 [0.745, 0.770] | 0.769 · 0.577 | 0.791 · 0.588 | 0.698 · 0.546 | 0.625 · 0.258 | 0.795 · 0.393 |
| **six-head CNN, SGD, MGDA** | 0.578 [0.556, 0.600] | 0.405 [0.381, 0.431] | 0.681 [0.667, 0.693] | 0.389 · 0.229 | 0.621 · 0.594 | 0.521 · 0.549 | 0.632 · 0.178 | 0.777 · 0.463 |
| **six-head CNN, SGD, MGDA-GN** | 0.713 [0.694, 0.729] | 0.464 [0.442, 0.491] | 0.754 [0.742, 0.765] | 0.740 · 0.556 | 0.791 · 0.608 | 0.571 · 0.321 | 0.639 · 0.221 | 0.800 · 0.459 |
| **six-head CNN, SGD, MGDA-LN** | 0.669 [0.652, 0.686] | 0.448 [0.431, 0.472] | 0.737 [0.724, 0.751] | 0.668 · 0.488 | 0.791 · 0.620 | 0.511 · 0.409 | 0.592 · 0.222 | 0.768 · 0.424 |
| **six-head CNN, SGD, MGDA-LGN** | 0.638 [0.620, 0.658] | 0.414 [0.394, 0.441] | 0.704 [0.688, 0.720] | 0.628 · 0.428 | 0.780 · 0.576 | 0.468 · 0.324 | 0.487 · 0.209 | 0.739 · 0.429 |
| **six-head CNN, SGD, SVD-PGA** | 0.718 [0.703, 0.732] | 0.482 [0.457, 0.514] | 0.768 [0.757, 0.778] | 0.744 · 0.603 | 0.787 · 0.630 | 0.613 · 0.477 | 0.659 · 0.196 | 0.795 · 0.431 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.738 [0.718, 0.756] | 0.491 [0.468, 0.520] | 0.767 [0.756, 0.778] | 0.695 · 0.552 | 0.791 · 0.597 | 0.692 · 0.538 | 0.661 · 0.286 | 0.798 · 0.429 |
| **six-head CNN, SGD, UPGrad** | 0.711 [0.698, 0.724] | 0.481 [0.457, 0.511] | 0.758 [0.744, 0.770] | 0.752 · 0.562 | 0.787 · 0.629 | 0.599 · 0.421 | 0.639 · 0.239 | 0.777 · 0.409 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.509 · 0.459 | 0.484 · 0.006 | 0.503 · 0.533 | 0.515 · 0.136 |
| **six-head CNN, SGD, MGDA** | 0.444 · 0.413 | 0.392 · 0.004 | 0.479 · 0.567 | 0.541 · 0.140 |
| **six-head CNN, SGD, MGDA-GN** | 0.516 · 0.475 | 0.492 · 0.010 | 0.461 · 0.510 | 0.525 · 0.104 |
| **six-head CNN, SGD, MGDA-LN** | 0.467 · 0.409 | 0.468 · 0.004 | 0.425 · 0.529 | 0.479 · 0.118 |
| **six-head CNN, SGD, MGDA-LGN** | 0.528 · 0.488 | 0.448 · 0.009 | 0.410 · 0.486 | 0.507 · 0.110 |
| **six-head CNN, SGD, SVD-PGA** | 0.507 · 0.491 | 0.498 · 0.007 | 0.462 · 0.528 | 0.496 · 0.136 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.582 · 0.458 | 0.494 · 0.004 | 0.515 · 0.556 | 0.546 · 0.156 |
| **six-head CNN, SGD, UPGrad** | 0.499 · 0.482 | 0.492 · 0.005 | 0.470 · 0.532 | 0.496 · 0.104 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.707 [0.696, 0.717] | 0.851 [0.844, 0.858] | 0.763 [0.754, 0.771] | 0.669 · 0.829 | 0.684 · 0.874 | 0.776 · 0.917 | 0.679 · 0.792 | 0.739 · 0.869 |
| **six-head CNN, SGD, MGDA** | 0.666 [0.651, 0.682] | 0.843 [0.834, 0.853] | 0.745 [0.734, 0.757] | 0.586 · 0.815 | 0.663 · 0.853 | 0.784 · 0.910 | 0.669 · 0.758 | 0.630 · 0.863 |
| **six-head CNN, SGD, MGDA-GN** | 0.684 [0.673, 0.695] | 0.836 [0.829, 0.846] | 0.748 [0.738, 0.757] | 0.652 · 0.833 | 0.683 · 0.854 | 0.773 · 0.912 | 0.667 · 0.793 | 0.694 · 0.882 |
| **six-head CNN, SGD, MGDA-LN** | 0.662 [0.649, 0.675] | 0.828 [0.818, 0.838] | 0.733 [0.721, 0.744] | 0.647 · 0.844 | 0.667 · 0.825 | 0.686 · 0.877 | 0.675 · 0.781 | 0.666 · 0.875 |
| **six-head CNN, SGD, MGDA-LGN** | 0.680 [0.666, 0.694] | 0.832 [0.823, 0.842] | 0.741 [0.729, 0.753] | 0.605 · 0.853 | 0.668 · 0.832 | 0.738 · 0.905 | 0.667 · 0.757 | 0.720 · 0.863 |
| **six-head CNN, SGD, SVD-PGA** | 0.685 [0.672, 0.697] | 0.847 [0.837, 0.857] | 0.758 [0.746, 0.770] | 0.662 · 0.834 | 0.692 · 0.872 | 0.711 · 0.894 | 0.660 · 0.783 | 0.703 · 0.865 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.697 [0.684, 0.709] | 0.838 [0.824, 0.854] | 0.762 [0.750, 0.774] | 0.650 · 0.830 | 0.687 · 0.843 | 0.761 · 0.912 | 0.669 · 0.779 | 0.720 · 0.879 |
| **six-head CNN, SGD, UPGrad** | 0.708 [0.692, 0.722] | 0.849 [0.838, 0.859] | 0.750 [0.736, 0.765] | 0.661 · 0.840 | 0.700 · 0.858 | 0.767 · 0.908 | 0.681 · 0.794 | 0.727 · 0.872 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.495 · 0.564 | 0.496 · 0.949 | 0.506 · 0.371 | 0.532 · 0.689 |
| **six-head CNN, SGD, MGDA** | 0.481 · 0.568 | 0.545 · 0.965 | 0.555 · 0.440 | 0.510 · 0.683 |
| **six-head CNN, SGD, MGDA-GN** | 0.485 · 0.547 | 0.531 · 0.951 | 0.519 · 0.416 | 0.499 · 0.696 |
| **six-head CNN, SGD, MGDA-LN** | 0.460 · 0.500 | 0.535 · 0.950 | 0.507 · 0.412 | 0.457 · 0.685 |
| **six-head CNN, SGD, MGDA-LGN** | 0.474 · 0.532 | 0.537 · 0.944 | 0.523 · 0.438 | 0.504 · 0.718 |
| **six-head CNN, SGD, SVD-PGA** | 0.476 · 0.562 | 0.498 · 0.953 | 0.543 · 0.424 | 0.474 · 0.704 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.486 · 0.544 | 0.549 · 0.955 | 0.533 · 0.429 | 0.505 · 0.693 |
| **six-head CNN, SGD, UPGrad** | 0.508 · 0.528 | 0.545 · 0.969 | 0.577 · 0.476 | 0.527 · 0.662 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.606 [0.593, 0.618] | 0.647 [0.630, 0.669] | 0.651 [0.639, 0.663] | 0.578 · 0.698 | 0.578 · 0.661 | 0.697 · 0.813 | 0.553 · 0.554 | 0.639 · 0.584 |
| **six-head CNN, SGD, MGDA** | 0.597 [0.580, 0.615] | 0.636 [0.614, 0.664] | 0.635 [0.620, 0.651] | 0.530 · 0.682 | 0.601 · 0.664 | 0.710 · 0.772 | 0.562 · 0.543 | 0.588 · 0.556 |
| **six-head CNN, SGD, MGDA-GN** | 0.603 [0.591, 0.616] | 0.645 [0.626, 0.668] | 0.648 [0.634, 0.661] | 0.589 · 0.724 | 0.584 · 0.656 | 0.696 · 0.780 | 0.562 · 0.554 | 0.656 · 0.657 |
| **six-head CNN, SGD, MGDA-LN** | 0.559 [0.543, 0.575] | 0.621 [0.600, 0.648] | 0.617 [0.602, 0.633] | 0.562 · 0.732 | 0.585 · 0.653 | 0.529 · 0.672 | 0.576 · 0.536 | 0.591 · 0.631 |
| **six-head CNN, SGD, MGDA-LGN** | 0.593 [0.576, 0.610] | 0.649 [0.630, 0.672] | 0.637 [0.623, 0.652] | 0.525 · 0.733 | 0.590 · 0.634 | 0.646 · 0.794 | 0.562 · 0.503 | 0.645 · 0.583 |
| **six-head CNN, SGD, SVD-PGA** | 0.583 [0.567, 0.598] | 0.646 [0.627, 0.672] | 0.644 [0.626, 0.663] | 0.591 · 0.735 | 0.590 · 0.646 | 0.577 · 0.731 | 0.556 · 0.549 | 0.603 · 0.591 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.606 [0.591, 0.620] | 0.648 [0.628, 0.674] | 0.660 [0.643, 0.676] | 0.582 · 0.728 | 0.578 · 0.590 | 0.678 · 0.781 | 0.562 · 0.556 | 0.633 · 0.637 |
| **six-head CNN, SGD, UPGrad** | 0.621 [0.602, 0.638] | 0.634 [0.614, 0.661] | 0.637 [0.617, 0.657] | 0.590 · 0.709 | 0.620 · 0.636 | 0.694 · 0.770 | 0.567 · 0.547 | 0.627 · 0.602 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.495 · 0.564 | 0.506 · 0.371 | 0.532 · 0.689 |
| **six-head CNN, SGD, MGDA** | 0.481 · 0.568 | 0.555 · 0.440 | 0.510 · 0.683 |
| **six-head CNN, SGD, MGDA-GN** | 0.485 · 0.547 | 0.519 · 0.416 | 0.499 · 0.696 |
| **six-head CNN, SGD, MGDA-LN** | 0.460 · 0.500 | 0.507 · 0.412 | 0.457 · 0.685 |
| **six-head CNN, SGD, MGDA-LGN** | 0.474 · 0.532 | 0.523 · 0.438 | 0.504 · 0.718 |
| **six-head CNN, SGD, SVD-PGA** | 0.476 · 0.562 | 0.543 · 0.424 | 0.474 · 0.704 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.486 · 0.544 | 0.533 · 0.429 | 0.505 · 0.693 |
| **six-head CNN, SGD, UPGrad** | 0.508 · 0.528 | 0.577 · 0.476 | 0.527 · 0.662 |
