# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.855 [0.840, 0.869] | 0.892 [0.878, 0.907] | 0.952 [0.947, 0.957] | 0.595 · 0.655 | 0.950 · 0.991 | 0.990 · 0.999 | 0.935 · 0.969 | 0.805 · 0.957 |
| **six-head CNN, SGD, MGDA** | 0.839 [0.821, 0.856] | 0.888 [0.872, 0.904] | 0.948 [0.941, 0.955] | 0.610 · 0.675 | 0.855 · 0.944 | 0.965 · 0.999 | 0.895 · 0.973 | 0.870 · 0.984 |
| **six-head CNN, SGD, MGDA-GN** | 0.877 [0.864, 0.891] | 0.951 [0.942, 0.960] | 0.981 [0.977, 0.984] | 0.580 · 0.674 | 0.910 · 0.986 | 0.990 · 0.998 | 0.930 · 0.981 | 0.975 · 0.998 |
| **six-head CNN, SGD, MGDA-LN** | 0.828 [0.812, 0.843] | 0.913 [0.901, 0.926] | 0.962 [0.957, 0.967] | 0.440 · 0.579 | 0.930 · 0.987 | 0.990 · 0.999 | 0.950 · 0.977 | 0.830 · 0.989 |
| **six-head CNN, SGD, MGDA-LGN** | 0.838 [0.822, 0.854] | 0.912 [0.898, 0.925] | 0.959 [0.952, 0.965] | 0.440 · 0.531 | 0.950 · 0.992 | 0.985 · 0.994 | 0.965 · 0.983 | 0.850 · 0.951 |
| **six-head CNN, SGD, SVD-PGA** | 0.866 [0.850, 0.882] | 0.915 [0.901, 0.929] | 0.967 [0.961, 0.972] | 0.570 · 0.630 | 0.925 · 0.991 | 0.965 · 0.994 | 0.935 · 0.955 | 0.935 · 0.988 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.870 [0.858, 0.882] | 0.938 [0.929, 0.946] | 0.976 [0.972, 0.980] | 0.485 · 0.619 | 0.945 · 0.999 | 0.995 · 1.000 | 0.960 · 0.989 | 0.965 · 0.993 |
| **six-head CNN, SGD, UPGrad** | 0.882 [0.868, 0.896] | 0.917 [0.903, 0.931] | 0.960 [0.953, 0.967] | 0.630 · 0.750 | 0.965 · 0.979 | 0.985 · 0.999 | 0.905 · 0.963 | 0.925 · 0.995 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.639 [0.623, 0.654] | 0.502 [0.483, 0.524] | 0.679 [0.667, 0.691] | 0.643 · 0.571 | 0.701 · 0.663 | 0.500 · 0.472 | 0.503 · 0.235 | 0.689 · 0.412 |
| **six-head CNN, SGD, MGDA** | 0.589 [0.574, 0.603] | 0.455 [0.435, 0.483] | 0.637 [0.624, 0.649] | 0.550 · 0.483 | 0.693 · 0.644 | 0.489 · 0.326 | 0.502 · 0.206 | 0.702 · 0.457 |
| **six-head CNN, SGD, MGDA-GN** | 0.614 [0.601, 0.625] | 0.434 [0.419, 0.456] | 0.624 [0.611, 0.636] | 0.676 · 0.513 | 0.701 · 0.627 | 0.489 · 0.497 | 0.574 · 0.223 | 0.638 · 0.452 |
| **six-head CNN, SGD, MGDA-LN** | 0.643 [0.625, 0.662] | 0.524 [0.502, 0.552] | 0.707 [0.693, 0.722] | 0.680 · 0.547 | 0.709 · 0.629 | 0.599 · 0.522 | 0.522 · 0.274 | 0.691 · 0.390 |
| **six-head CNN, SGD, MGDA-LGN** | 0.624 [0.604, 0.644] | 0.464 [0.448, 0.490] | 0.654 [0.639, 0.669] | 0.570 · 0.536 | 0.709 · 0.595 | 0.596 · 0.466 | 0.533 · 0.238 | 0.695 · 0.526 |
| **six-head CNN, SGD, SVD-PGA** | 0.634 [0.611, 0.656] | 0.463 [0.442, 0.493] | 0.676 [0.658, 0.693] | 0.653 · 0.493 | 0.701 · 0.626 | 0.610 · 0.535 | 0.536 · 0.240 | 0.632 · 0.444 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.606 [0.588, 0.623] | 0.454 [0.433, 0.482] | 0.666 [0.649, 0.682] | 0.631 · 0.478 | 0.670 · 0.624 | 0.507 · 0.527 | 0.540 · 0.244 | 0.666 · 0.464 |
| **six-head CNN, SGD, UPGrad** | 0.615 [0.602, 0.627] | 0.481 [0.460, 0.506] | 0.663 [0.650, 0.674] | 0.626 · 0.560 | 0.701 · 0.631 | 0.528 · 0.460 | 0.533 · 0.275 | 0.691 · 0.441 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.611 · 0.514 | 0.476 · 0.540 | 0.565 · 0.159 |
| **six-head CNN, SGD, MGDA** | 0.442 · 0.445 | 0.526 · 0.511 | 0.538 · 0.181 |
| **six-head CNN, SGD, MGDA-GN** | 0.499 · 0.362 | 0.500 · 0.490 | 0.469 · 0.108 |
| **six-head CNN, SGD, MGDA-LN** | 0.516 · 0.481 | 0.469 · 0.573 | 0.515 · 0.160 |
| **six-head CNN, SGD, MGDA-LGN** | 0.504 · 0.393 | 0.446 · 0.537 | 0.523 · 0.179 |
| **six-head CNN, SGD, SVD-PGA** | 0.448 · 0.430 | 0.516 · 0.487 | 0.500 · 0.123 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.500 · 0.465 | 0.460 · 0.473 | 0.550 · 0.159 |
| **six-head CNN, SGD, UPGrad** | 0.509 · 0.397 | 0.427 · 0.547 | 0.478 · 0.101 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.693 [0.678, 0.706] | 0.485 [0.466, 0.507] | 0.754 [0.743, 0.764] | 0.746 · 0.564 | 0.791 · 0.655 | 0.500 · 0.467 | 0.528 · 0.221 | 0.763 · 0.412 |
| **six-head CNN, SGD, MGDA** | 0.638 [0.623, 0.651] | 0.425 [0.405, 0.455] | 0.697 [0.686, 0.709] | 0.569 · 0.416 | 0.776 · 0.629 | 0.493 · 0.310 | 0.554 · 0.191 | 0.786 · 0.453 |
| **six-head CNN, SGD, MGDA-GN** | 0.682 [0.671, 0.693] | 0.410 [0.395, 0.432] | 0.687 [0.675, 0.699] | 0.761 · 0.499 | 0.776 · 0.610 | 0.493 · 0.461 | 0.641 · 0.208 | 0.747 · 0.448 |
| **six-head CNN, SGD, MGDA-LN** | 0.714 [0.696, 0.732] | 0.510 [0.484, 0.537] | 0.776 [0.764, 0.787] | 0.744 · 0.527 | 0.799 · 0.618 | 0.629 · 0.518 | 0.609 · 0.263 | 0.768 · 0.381 |
| **six-head CNN, SGD, MGDA-LGN** | 0.702 [0.684, 0.721] | 0.448 [0.430, 0.474] | 0.731 [0.718, 0.743] | 0.676 · 0.518 | 0.766 · 0.579 | 0.648 · 0.459 | 0.627 · 0.222 | 0.775 · 0.520 |
| **six-head CNN, SGD, SVD-PGA** | 0.698 [0.677, 0.719] | 0.446 [0.424, 0.475] | 0.747 [0.733, 0.761] | 0.725 · 0.478 | 0.736 · 0.611 | 0.660 · 0.526 | 0.608 · 0.226 | 0.713 · 0.442 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.673 [0.656, 0.690] | 0.436 [0.413, 0.465] | 0.741 [0.727, 0.753] | 0.722 · 0.464 | 0.760 · 0.606 | 0.510 · 0.518 | 0.611 · 0.231 | 0.747 · 0.461 |
| **six-head CNN, SGD, UPGrad** | 0.695 [0.684, 0.706] | 0.467 [0.447, 0.491] | 0.745 [0.734, 0.755] | 0.718 · 0.542 | 0.791 · 0.628 | 0.574 · 0.427 | 0.627 · 0.263 | 0.768 · 0.441 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.611 · 0.514 | 0.490 · 0.006 | 0.476 · 0.540 | 0.565 · 0.159 |
| **six-head CNN, SGD, MGDA** | 0.442 · 0.445 | 0.472 · 0.004 | 0.526 · 0.511 | 0.538 · 0.181 |
| **six-head CNN, SGD, MGDA-GN** | 0.499 · 0.362 | 0.488 · 0.005 | 0.500 · 0.490 | 0.469 · 0.108 |
| **six-head CNN, SGD, MGDA-LN** | 0.516 · 0.481 | 0.482 · 0.004 | 0.469 · 0.573 | 0.515 · 0.160 |
| **six-head CNN, SGD, MGDA-LGN** | 0.504 · 0.393 | 0.460 · 0.005 | 0.446 · 0.537 | 0.523 · 0.179 |
| **six-head CNN, SGD, SVD-PGA** | 0.448 · 0.430 | 0.462 · 0.004 | 0.516 · 0.487 | 0.500 · 0.123 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.500 · 0.465 | 0.486 · 0.004 | 0.460 · 0.473 | 0.550 · 0.159 |
| **six-head CNN, SGD, UPGrad** | 0.509 · 0.397 | 0.488 · 0.011 | 0.427 · 0.547 | 0.478 · 0.101 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.666 [0.651, 0.682] | 0.837 [0.830, 0.844] | 0.739 [0.726, 0.750] | 0.630 · 0.854 | 0.684 · 0.864 | 0.768 · 0.913 | 0.610 · 0.774 | 0.695 · 0.864 |
| **six-head CNN, SGD, MGDA** | 0.681 [0.663, 0.699] | 0.827 [0.817, 0.838] | 0.743 [0.730, 0.757] | 0.599 · 0.817 | 0.631 · 0.827 | 0.783 · 0.911 | 0.692 · 0.786 | 0.685 · 0.852 |
| **six-head CNN, SGD, MGDA-GN** | 0.696 [0.689, 0.704] | 0.847 [0.836, 0.859] | 0.756 [0.746, 0.766] | 0.677 · 0.833 | 0.687 · 0.851 | 0.720 · 0.900 | 0.658 · 0.795 | 0.746 · 0.873 |
| **six-head CNN, SGD, MGDA-LN** | 0.692 [0.679, 0.704] | 0.841 [0.832, 0.851] | 0.750 [0.738, 0.761] | 0.642 · 0.846 | 0.684 · 0.860 | 0.727 · 0.909 | 0.675 · 0.781 | 0.734 · 0.873 |
| **six-head CNN, SGD, MGDA-LGN** | 0.683 [0.671, 0.695] | 0.843 [0.835, 0.851] | 0.755 [0.745, 0.764] | 0.641 · 0.829 | 0.684 · 0.870 | 0.708 · 0.911 | 0.667 · 0.792 | 0.721 · 0.871 |
| **six-head CNN, SGD, SVD-PGA** | 0.679 [0.664, 0.693] | 0.833 [0.824, 0.842] | 0.727 [0.713, 0.740] | 0.664 · 0.814 | 0.687 · 0.856 | 0.731 · 0.900 | 0.646 · 0.745 | 0.685 · 0.873 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.688 [0.676, 0.699] | 0.842 [0.833, 0.851] | 0.755 [0.745, 0.764] | 0.677 · 0.823 | 0.645 · 0.845 | 0.740 · 0.906 | 0.648 · 0.786 | 0.728 · 0.870 |
| **six-head CNN, SGD, UPGrad** | 0.685 [0.672, 0.698] | 0.845 [0.836, 0.854] | 0.752 [0.740, 0.763] | 0.674 · 0.828 | 0.679 · 0.864 | 0.703 · 0.904 | 0.685 · 0.793 | 0.703 · 0.876 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.447 · 0.494 | 0.496 · 0.946 | 0.498 · 0.352 | 0.496 · 0.668 |
| **six-head CNN, SGD, MGDA** | 0.493 · 0.528 | 0.498 · 0.953 | 0.566 · 0.474 | 0.530 · 0.677 |
| **six-head CNN, SGD, MGDA-GN** | 0.500 · 0.598 | 0.547 · 0.963 | 0.523 · 0.423 | 0.465 · 0.682 |
| **six-head CNN, SGD, MGDA-LN** | 0.500 · 0.503 | 0.492 · 0.947 | 0.512 · 0.425 | 0.494 · 0.666 |
| **six-head CNN, SGD, MGDA-LGN** | 0.482 · 0.556 | 0.496 · 0.963 | 0.535 · 0.464 | 0.462 · 0.650 |
| **six-head CNN, SGD, SVD-PGA** | 0.492 · 0.524 | 0.537 · 0.979 | 0.518 · 0.384 | 0.511 · 0.695 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.491 · 0.565 | 0.533 · 0.956 | 0.522 · 0.431 | 0.481 · 0.699 |
| **six-head CNN, SGD, UPGrad** | 0.485 · 0.567 | 0.541 · 0.962 | 0.511 · 0.363 | 0.489 · 0.677 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.564 [0.546, 0.582] | 0.609 [0.591, 0.634] | 0.612 [0.593, 0.631] | 0.502 · 0.695 | 0.578 · 0.636 | 0.685 · 0.769 | 0.541 · 0.517 | 0.599 · 0.587 |
| **six-head CNN, SGD, MGDA** | 0.610 [0.588, 0.633] | 0.635 [0.615, 0.660] | 0.642 [0.624, 0.661] | 0.542 · 0.691 | 0.588 · 0.600 | 0.705 · 0.760 | 0.581 · 0.568 | 0.619 · 0.643 |
| **six-head CNN, SGD, MGDA-GN** | 0.593 [0.583, 0.604] | 0.646 [0.630, 0.668] | 0.650 [0.636, 0.664] | 0.597 · 0.722 | 0.584 · 0.616 | 0.594 · 0.756 | 0.555 · 0.565 | 0.644 · 0.601 |
| **six-head CNN, SGD, MGDA-LN** | 0.587 [0.572, 0.602] | 0.630 [0.610, 0.656] | 0.633 [0.616, 0.650] | 0.558 · 0.705 | 0.578 · 0.604 | 0.602 · 0.767 | 0.575 · 0.566 | 0.632 · 0.624 |
| **six-head CNN, SGD, MGDA-LGN** | 0.579 [0.563, 0.595] | 0.630 [0.614, 0.652] | 0.649 [0.636, 0.663] | 0.560 · 0.705 | 0.578 · 0.674 | 0.582 · 0.790 | 0.562 · 0.542 | 0.621 · 0.584 |
| **six-head CNN, SGD, SVD-PGA** | 0.583 [0.565, 0.600] | 0.625 [0.606, 0.649] | 0.620 [0.603, 0.637] | 0.590 · 0.725 | 0.584 · 0.600 | 0.608 · 0.770 | 0.516 · 0.527 | 0.653 · 0.596 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.591 [0.577, 0.606] | 0.652 [0.639, 0.670] | 0.654 [0.641, 0.667] | 0.600 · 0.717 | 0.571 · 0.668 | 0.636 · 0.770 | 0.520 · 0.567 | 0.626 · 0.590 |
| **six-head CNN, SGD, UPGrad** | 0.583 [0.567, 0.599] | 0.638 [0.618, 0.660] | 0.640 [0.625, 0.656] | 0.597 · 0.720 | 0.584 · 0.665 | 0.565 · 0.782 | 0.567 · 0.534 | 0.625 · 0.589 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.447 · 0.494 | 0.498 · 0.352 | 0.496 · 0.668 |
| **six-head CNN, SGD, MGDA** | 0.493 · 0.528 | 0.566 · 0.474 | 0.530 · 0.677 |
| **six-head CNN, SGD, MGDA-GN** | 0.500 · 0.598 | 0.523 · 0.423 | 0.465 · 0.682 |
| **six-head CNN, SGD, MGDA-LN** | 0.500 · 0.503 | 0.512 · 0.425 | 0.494 · 0.666 |
| **six-head CNN, SGD, MGDA-LGN** | 0.482 · 0.556 | 0.535 · 0.464 | 0.462 · 0.650 |
| **six-head CNN, SGD, SVD-PGA** | 0.492 · 0.524 | 0.518 · 0.384 | 0.511 · 0.695 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.491 · 0.565 | 0.522 · 0.431 | 0.481 · 0.699 |
| **six-head CNN, SGD, UPGrad** | 0.485 · 0.567 | 0.511 · 0.363 | 0.489 · 0.677 |
