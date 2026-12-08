# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.003`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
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
| **six-head small ResNet, SGD, LS** | 0.887 [0.872, 0.902] | 0.933 [0.921, 0.945] | 0.974 [0.969, 0.979] | 0.615 · 0.672 | 0.965 · 0.992 | 0.990 · 1.000 | 0.965 · 0.983 | 0.900 · 0.999 |
| **six-head small ResNet, SGD, MGDA** | 0.867 [0.851, 0.883] | 0.911 [0.901, 0.921] | 0.947 [0.942, 0.952] | 0.605 · 0.589 | 0.900 · 0.985 | 0.990 · 0.999 | 0.905 · 0.935 | 0.935 · 0.984 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.884 [0.868, 0.900] | 0.949 [0.939, 0.958] | 0.977 [0.972, 0.981] | 0.630 · 0.683 | 0.940 · 0.994 | 0.990 · 0.998 | 0.920 · 0.979 | 0.940 · 0.993 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.882 [0.867, 0.896] | 0.953 [0.941, 0.963] | 0.981 [0.977, 0.985] | 0.615 · 0.687 | 0.960 · 0.986 | 0.995 · 1.000 | 0.915 · 0.963 | 0.925 · 0.995 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.875 [0.859, 0.890] | 0.944 [0.932, 0.955] | 0.977 [0.972, 0.981] | 0.600 · 0.682 | 0.945 · 0.995 | 0.990 · 0.997 | 0.935 · 0.973 | 0.905 · 0.992 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.884 [0.867, 0.900] | 0.922 [0.911, 0.933] | 0.962 [0.956, 0.968] | 0.630 · 0.675 | 0.935 · 0.995 | 0.965 · 0.997 | 0.950 · 0.984 | 0.940 · 0.985 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.890 [0.874, 0.905] | 0.939 [0.929, 0.947] | 0.971 [0.966, 0.976] | 0.630 · 0.680 | 0.945 · 0.998 | 0.970 · 0.996 | 0.960 · 0.986 | 0.945 · 0.994 |
| **six-head small ResNet, SGD, UPGrad** | 0.898 [0.885, 0.911] | 0.961 [0.953, 0.968] | 0.983 [0.979, 0.986] | 0.560 · 0.661 | 0.985 · 0.998 | 0.995 · 1.000 | 0.960 · 0.971 | 0.990 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.616 [0.603, 0.627] | 0.510 [0.489, 0.536] | 0.689 [0.677, 0.701] | 0.673 · 0.582 | 0.684 · 0.627 | 0.500 · 0.644 | 0.558 · 0.211 | 0.704 · 0.397 |
| **six-head small ResNet, SGD, MGDA** | 0.531 [0.506, 0.554] | 0.400 [0.386, 0.422] | 0.593 [0.578, 0.607] | 0.466 · 0.397 | 0.579 · 0.528 | 0.500 · 0.500 | 0.505 · 0.237 | 0.697 · 0.459 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.628 [0.605, 0.650] | 0.467 [0.447, 0.495] | 0.662 [0.644, 0.678] | 0.686 · 0.539 | 0.699 · 0.626 | 0.591 · 0.512 | 0.522 · 0.223 | 0.612 · 0.416 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.637 [0.616, 0.657] | 0.465 [0.447, 0.488] | 0.674 [0.658, 0.690] | 0.644 · 0.525 | 0.693 · 0.628 | 0.610 · 0.518 | 0.526 · 0.185 | 0.704 · 0.467 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.620 [0.593, 0.645] | 0.467 [0.436, 0.507] | 0.652 [0.628, 0.673] | 0.579 · 0.445 | 0.686 · 0.645 | 0.559 · 0.515 | 0.514 · 0.243 | 0.617 · 0.405 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.626 [0.603, 0.648] | 0.474 [0.451, 0.506] | 0.669 [0.649, 0.688] | 0.687 · 0.570 | 0.703 · 0.627 | 0.604 · 0.422 | 0.533 · 0.190 | 0.559 · 0.408 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.616 [0.594, 0.638] | 0.482 [0.458, 0.516] | 0.668 [0.648, 0.687] | 0.611 · 0.581 | 0.693 · 0.619 | 0.591 · 0.500 | 0.541 · 0.191 | 0.568 · 0.406 |
| **six-head small ResNet, SGD, UPGrad** | 0.636 [0.616, 0.655] | 0.514 [0.495, 0.536] | 0.699 [0.686, 0.712] | 0.672 · 0.585 | 0.686 · 0.650 | 0.612 · 0.502 | 0.542 · 0.289 | 0.672 · 0.413 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.502 · 0.465 | 0.450 · 0.566 | 0.540 · 0.183 |
| **six-head small ResNet, SGD, MGDA** | 0.435 · 0.405 | 0.419 · 0.444 | 0.492 · 0.118 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.464 · 0.430 | 0.485 · 0.520 | 0.484 · 0.108 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.488 · 0.424 | 0.473 · 0.505 | 0.489 · 0.095 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.573 · 0.555 | 0.486 · 0.518 | 0.514 · 0.122 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.490 · 0.531 | 0.508 · 0.547 | 0.511 · 0.099 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.469 · 0.523 | 0.517 · 0.531 | 0.527 · 0.111 |
| **six-head small ResNet, SGD, UPGrad** | 0.500 · 0.527 | 0.449 · 0.547 | 0.496 · 0.092 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.686 [0.673, 0.697] | 0.502 [0.480, 0.528] | 0.776 [0.766, 0.785] | 0.767 · 0.575 | 0.771 · 0.626 | 0.500 · 0.638 | 0.642 · 0.204 | 0.782 · 0.394 |
| **six-head small ResNet, SGD, MGDA** | 0.574 [0.551, 0.596] | 0.366 [0.351, 0.387] | 0.666 [0.653, 0.679] | 0.510 · 0.315 | 0.590 · 0.424 | 0.500 · 0.497 | 0.566 · 0.227 | 0.783 · 0.455 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.710 [0.689, 0.730] | 0.459 [0.440, 0.486] | 0.752 [0.741, 0.764] | 0.762 · 0.530 | 0.787 · 0.613 | 0.669 · 0.506 | 0.609 · 0.216 | 0.689 · 0.414 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.689 [0.670, 0.708] | 0.433 [0.415, 0.458] | 0.734 [0.719, 0.749] | 0.707 · 0.491 | 0.743 · 0.594 | 0.669 · 0.514 | 0.612 · 0.182 | 0.705 · 0.452 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.651 [0.626, 0.675] | 0.391 [0.367, 0.428] | 0.692 [0.672, 0.710] | 0.670 · 0.437 | 0.735 · 0.613 | 0.639 · 0.507 | 0.547 · 0.232 | 0.547 · 0.256 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.681 [0.661, 0.700] | 0.399 [0.382, 0.427] | 0.713 [0.699, 0.728] | 0.768 · 0.566 | 0.786 · 0.617 | 0.683 · 0.416 | 0.612 · 0.190 | 0.518 · 0.246 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.678 [0.659, 0.697] | 0.411 [0.391, 0.442] | 0.719 [0.704, 0.734] | 0.743 · 0.581 | 0.783 · 0.609 | 0.677 · 0.493 | 0.618 · 0.190 | 0.513 · 0.264 |
| **six-head small ResNet, SGD, UPGrad** | 0.691 [0.672, 0.708] | 0.475 [0.454, 0.498] | 0.750 [0.738, 0.761] | 0.765 · 0.575 | 0.628 · 0.507 | 0.659 · 0.492 | 0.633 · 0.287 | 0.756 · 0.408 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.502 · 0.465 | 0.486 · 0.005 | 0.450 · 0.566 | 0.540 · 0.183 |
| **six-head small ResNet, SGD, MGDA** | 0.435 · 0.405 | 0.462 · 0.004 | 0.419 · 0.444 | 0.492 · 0.118 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.464 · 0.430 | 0.498 · 0.008 | 0.485 · 0.520 | 0.484 · 0.108 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.488 · 0.424 | 0.408 · 0.005 | 0.473 · 0.505 | 0.489 · 0.095 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.573 · 0.555 | 0.376 · 0.007 | 0.486 · 0.518 | 0.514 · 0.122 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.490 · 0.531 | 0.388 · 0.006 | 0.508 · 0.547 | 0.511 · 0.099 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.469 · 0.523 | 0.398 · 0.009 | 0.517 · 0.531 | 0.527 · 0.111 |
| **six-head small ResNet, SGD, UPGrad** | 0.500 · 0.527 | 0.418 · 0.007 | 0.449 · 0.547 | 0.496 · 0.092 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.694 [0.680, 0.708] | 0.847 [0.839, 0.855] | 0.761 [0.751, 0.770] | 0.675 · 0.858 | 0.683 · 0.875 | 0.735 · 0.865 | 0.677 · 0.784 | 0.707 · 0.875 |
| **six-head small ResNet, SGD, MGDA** | 0.697 [0.683, 0.710] | 0.822 [0.812, 0.833] | 0.734 [0.723, 0.745] | 0.687 · 0.809 | 0.700 · 0.824 | 0.742 · 0.901 | 0.673 · 0.770 | 0.706 · 0.878 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.691 [0.675, 0.708] | 0.852 [0.844, 0.861] | 0.757 [0.745, 0.769] | 0.697 · 0.870 | 0.679 · 0.846 | 0.778 · 0.909 | 0.669 · 0.788 | 0.668 · 0.870 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.674 [0.659, 0.689] | 0.827 [0.819, 0.837] | 0.734 [0.722, 0.745] | 0.651 · 0.844 | 0.684 · 0.865 | 0.674 · 0.851 | 0.669 · 0.781 | 0.700 · 0.873 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.691 [0.672, 0.709] | 0.837 [0.825, 0.849] | 0.751 [0.736, 0.765] | 0.669 · 0.864 | 0.671 · 0.854 | 0.739 · 0.900 | 0.652 · 0.770 | 0.732 · 0.874 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.679 [0.662, 0.696] | 0.847 [0.838, 0.856] | 0.757 [0.746, 0.768] | 0.635 · 0.857 | 0.687 · 0.844 | 0.722 · 0.900 | 0.662 · 0.795 | 0.674 · 0.874 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.684 [0.667, 0.700] | 0.840 [0.831, 0.850] | 0.743 [0.730, 0.755] | 0.685 · 0.870 | 0.675 · 0.846 | 0.778 · 0.910 | 0.679 · 0.785 | 0.639 · 0.808 |
| **six-head small ResNet, SGD, UPGrad** | 0.680 [0.666, 0.693] | 0.836 [0.828, 0.844] | 0.752 [0.742, 0.761] | 0.659 · 0.818 | 0.670 · 0.871 | 0.717 · 0.898 | 0.658 · 0.784 | 0.703 · 0.873 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.503 · 0.553 | 0.492 · 0.945 | 0.502 · 0.385 | 0.511 · 0.698 |
| **six-head small ResNet, SGD, MGDA** | 0.505 · 0.532 | 0.494 · 0.944 | 0.522 · 0.378 | 0.504 · 0.665 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.500 · 0.563 | 0.590 · 0.973 | 0.522 · 0.420 | 0.522 · 0.702 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.493 · 0.511 | 0.498 · 0.944 | 0.541 · 0.437 | 0.459 · 0.662 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.517 · 0.555 | 0.563 · 0.957 | 0.525 · 0.455 | 0.540 · 0.703 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.504 · 0.545 | 0.535 · 0.972 | 0.558 · 0.470 | 0.483 · 0.716 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.488 · 0.544 | 0.625 · 0.969 | 0.525 · 0.415 | 0.534 · 0.707 |
| **six-head small ResNet, SGD, UPGrad** | 0.480 · 0.532 | 0.494 · 0.946 | 0.513 · 0.405 | 0.467 · 0.710 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.597 [0.580, 0.615] | 0.649 [0.633, 0.670] | 0.650 [0.635, 0.664] | 0.606 · 0.706 | 0.585 · 0.639 | 0.619 · 0.772 | 0.560 · 0.553 | 0.622 · 0.600 |
| **six-head small ResNet, SGD, MGDA** | 0.608 [0.591, 0.626] | 0.626 [0.608, 0.650] | 0.625 [0.610, 0.641] | 0.609 · 0.724 | 0.629 · 0.576 | 0.651 · 0.755 | 0.569 · 0.521 | 0.612 · 0.631 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.602 [0.583, 0.622] | 0.651 [0.631, 0.674] | 0.651 [0.634, 0.668] | 0.624 · 0.733 | 0.578 · 0.639 | 0.708 · 0.782 | 0.547 · 0.542 | 0.597 · 0.620 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.579 [0.560, 0.596] | 0.614 [0.596, 0.639] | 0.614 [0.597, 0.631] | 0.583 · 0.721 | 0.578 · 0.676 | 0.554 · 0.670 | 0.554 · 0.521 | 0.640 · 0.626 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.609 [0.588, 0.629] | 0.652 [0.629, 0.680] | 0.655 [0.636, 0.673] | 0.590 · 0.723 | 0.585 · 0.653 | 0.720 · 0.789 | 0.526 · 0.529 | 0.630 · 0.652 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.607 [0.586, 0.627] | 0.660 [0.643, 0.682] | 0.659 [0.644, 0.673] | 0.587 · 0.730 | 0.578 · 0.618 | 0.683 · 0.783 | 0.562 · 0.591 | 0.603 · 0.643 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.604 [0.586, 0.622] | 0.647 [0.626, 0.671] | 0.641 [0.625, 0.656] | 0.609 · 0.733 | 0.579 · 0.640 | 0.708 · 0.790 | 0.568 · 0.537 | 0.608 · 0.604 |
| **six-head small ResNet, SGD, UPGrad** | 0.572 [0.557, 0.588] | 0.649 [0.634, 0.668] | 0.640 [0.625, 0.655] | 0.586 · 0.723 | 0.549 · 0.642 | 0.574 · 0.772 | 0.555 · 0.546 | 0.603 · 0.614 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.503 · 0.553 | 0.502 · 0.385 | 0.511 · 0.698 |
| **six-head small ResNet, SGD, MGDA** | 0.505 · 0.532 | 0.522 · 0.378 | 0.504 · 0.665 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.500 · 0.563 | 0.522 · 0.420 | 0.522 · 0.702 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.493 · 0.511 | 0.541 · 0.437 | 0.459 · 0.662 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.517 · 0.555 | 0.525 · 0.455 | 0.540 · 0.703 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.504 · 0.545 | 0.558 · 0.470 | 0.483 · 0.716 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.488 · 0.544 | 0.525 · 0.415 | 0.534 · 0.707 |
| **six-head small ResNet, SGD, UPGrad** | 0.480 · 0.532 | 0.513 · 0.405 | 0.467 · 0.710 |
