# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA: seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.910 [0.899, 0.921] | 0.948 [0.936, 0.960] | 0.975 [0.969, 0.980] | 0.705 · 0.714 | 0.975 · 0.991 | 1.000 · 1.000 | 0.925 · 0.967 | 0.945 · 1.000 |
| **six-head CNN, SGD, MGDA** | 0.853 [0.838, 0.869] | 0.912 [0.899, 0.924] | 0.956 [0.948, 0.962] | 0.610 · 0.648 | 0.885 · 0.957 | 0.980 · 0.999 | 0.955 · 0.977 | 0.835 · 0.928 |
| **six-head CNN, SGD, MGDA-GN** | 0.873 [0.858, 0.887] | 0.935 [0.925, 0.945] | 0.970 [0.964, 0.975] | 0.580 · 0.625 | 0.900 · 0.971 | 0.990 · 1.000 | 0.910 · 0.978 | 0.985 · 1.000 |
| **six-head CNN, SGD, MGDA-LN** | 0.861 [0.845, 0.877] | 0.931 [0.920, 0.942] | 0.970 [0.965, 0.975] | 0.560 · 0.638 | 0.905 · 0.972 | 0.980 · 1.000 | 0.895 · 0.958 | 0.965 · 0.994 |
| **six-head CNN, SGD, MGDA-LGN** | 0.876 [0.862, 0.889] | 0.945 [0.935, 0.954] | 0.974 [0.970, 0.979] | 0.590 · 0.655 | 0.890 · 0.971 | 0.975 · 0.993 | 0.945 · 0.992 | 0.980 · 1.000 |
| **six-head CNN, SGD, SVD-PGA** | 0.866 [0.851, 0.882] | 0.908 [0.895, 0.922] | 0.965 [0.959, 0.971] | 0.590 · 0.620 | 0.910 · 0.976 | 0.970 · 0.992 | 0.955 · 0.979 | 0.905 · 0.991 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.864 [0.849, 0.878] | 0.883 [0.867, 0.903] | 0.957 [0.950, 0.964] | 0.550 · 0.611 | 0.890 · 0.981 | 0.980 · 0.999 | 0.925 · 0.984 | 0.975 · 1.000 |
| **six-head CNN, SGD, UPGrad** | 0.907 [0.895, 0.919] | 0.954 [0.947, 0.961] | 0.978 [0.975, 0.982] | 0.715 · 0.641 | 0.960 · 0.983 | 0.964 · 0.998 | 0.975 · 0.990 | 0.920 · 0.995 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.671 [0.656, 0.687] | 0.523 [0.502, 0.549] | 0.710 [0.697, 0.721] | 0.634 · 0.591 | 0.711 · 0.639 | 0.677 · 0.456 | 0.520 · 0.336 | 0.679 · 0.449 |
| **six-head CNN, SGD, MGDA** | 0.573 [0.554, 0.593] | 0.442 [0.423, 0.467] | 0.650 [0.634, 0.665] | 0.540 · 0.498 | 0.686 · 0.620 | 0.524 · 0.498 | 0.539 · 0.232 | 0.655 · 0.450 |
| **six-head CNN, SGD, MGDA-GN** | 0.662 [0.644, 0.679] | 0.413 [0.393, 0.441] | 0.639 [0.620, 0.658] | 0.625 · 0.506 | 0.686 · 0.564 | 0.693 · 0.507 | 0.551 · 0.246 | 0.708 · 0.449 |
| **six-head CNN, SGD, MGDA-LN** | 0.620 [0.606, 0.634] | 0.438 [0.417, 0.469] | 0.642 [0.629, 0.656] | 0.670 · 0.540 | 0.701 · 0.598 | 0.510 · 0.408 | 0.537 · 0.218 | 0.666 · 0.449 |
| **six-head CNN, SGD, MGDA-LGN** | 0.583 [0.559, 0.607] | 0.444 [0.424, 0.468] | 0.645 [0.626, 0.663] | 0.529 · 0.504 | 0.703 · 0.605 | 0.491 · 0.464 | 0.516 · 0.229 | 0.699 · 0.487 |
| **six-head CNN, SGD, SVD-PGA** | 0.635 [0.613, 0.656] | 0.417 [0.403, 0.439] | 0.634 [0.617, 0.650] | 0.632 · 0.520 | 0.674 · 0.589 | 0.626 · 0.427 | 0.528 · 0.233 | 0.668 · 0.445 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.633 [0.612, 0.654] | 0.448 [0.428, 0.476] | 0.661 [0.645, 0.678] | 0.626 · 0.521 | 0.628 · 0.551 | 0.643 · 0.489 | 0.530 · 0.260 | 0.713 · 0.454 |
| **six-head CNN, SGD, UPGrad** | 0.637 [0.617, 0.656] | 0.504 [0.485, 0.532] | 0.696 [0.682, 0.709] | 0.582 · 0.512 | 0.709 · 0.626 | 0.576 · 0.468 | 0.571 · 0.234 | 0.691 · 0.442 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.490 · 0.525 | 0.587 · 0.584 | 0.512 · 0.130 |
| **six-head CNN, SGD, MGDA** | 0.453 · 0.450 | 0.422 · 0.463 | 0.500 · 0.107 |
| **six-head CNN, SGD, MGDA-GN** | 0.511 · 0.387 | 0.509 · 0.444 | 0.546 · 0.145 |
| **six-head CNN, SGD, MGDA-LN** | 0.494 · 0.376 | 0.465 · 0.483 | 0.492 · 0.095 |
| **six-head CNN, SGD, MGDA-LGN** | 0.428 · 0.434 | 0.481 · 0.483 | 0.495 · 0.112 |
| **six-head CNN, SGD, SVD-PGA** | 0.493 · 0.363 | 0.487 · 0.459 | 0.514 · 0.143 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.495 · 0.442 | 0.501 · 0.480 | 0.514 · 0.158 |
| **six-head CNN, SGD, UPGrad** | 0.507 · 0.518 | 0.499 · 0.540 | 0.477 · 0.114 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.721 [0.706, 0.737] | 0.494 [0.472, 0.520] | 0.768 [0.758, 0.779] | 0.744 · 0.589 | 0.781 · 0.634 | 0.751 · 0.454 | 0.571 · 0.321 | 0.645 · 0.345 |
| **six-head CNN, SGD, MGDA** | 0.623 [0.604, 0.642] | 0.418 [0.399, 0.444] | 0.721 [0.707, 0.735] | 0.554 · 0.435 | 0.757 · 0.604 | 0.537 · 0.490 | 0.621 · 0.219 | 0.710 · 0.435 |
| **six-head CNN, SGD, MGDA-GN** | 0.745 [0.728, 0.760] | 0.401 [0.381, 0.428] | 0.731 [0.717, 0.745] | 0.722 · 0.481 | 0.772 · 0.548 | 0.762 · 0.499 | 0.630 · 0.233 | 0.795 · 0.445 |
| **six-head CNN, SGD, MGDA-LN** | 0.689 [0.675, 0.703] | 0.417 [0.396, 0.448] | 0.713 [0.702, 0.724] | 0.757 · 0.514 | 0.784 · 0.582 | 0.566 · 0.406 | 0.615 · 0.202 | 0.711 · 0.445 |
| **six-head CNN, SGD, MGDA-LGN** | 0.638 [0.614, 0.661] | 0.414 [0.395, 0.440] | 0.705 [0.689, 0.723] | 0.526 · 0.432 | 0.763 · 0.583 | 0.541 · 0.451 | 0.584 · 0.214 | 0.788 · 0.483 |
| **six-head CNN, SGD, SVD-PGA** | 0.713 [0.692, 0.734] | 0.403 [0.388, 0.425] | 0.723 [0.709, 0.736] | 0.721 · 0.489 | 0.756 · 0.571 | 0.688 · 0.420 | 0.603 · 0.219 | 0.752 · 0.442 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.712 [0.693, 0.732] | 0.438 [0.419, 0.465] | 0.748 [0.736, 0.760] | 0.736 · 0.514 | 0.690 · 0.535 | 0.714 · 0.481 | 0.599 · 0.249 | 0.798 · 0.450 |
| **six-head CNN, SGD, UPGrad** | 0.676 [0.657, 0.694] | 0.430 [0.410, 0.457] | 0.719 [0.708, 0.731] | 0.663 · 0.481 | 0.784 · 0.616 | 0.641 · 0.465 | 0.644 · 0.220 | 0.608 · 0.203 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.490 · 0.525 | 0.412 · 0.006 | 0.587 · 0.584 | 0.512 · 0.130 |
| **six-head CNN, SGD, MGDA** | 0.453 · 0.450 | 0.460 · 0.005 | 0.422 · 0.463 | 0.500 · 0.107 |
| **six-head CNN, SGD, MGDA-GN** | 0.511 · 0.387 | 0.486 · 0.004 | 0.509 · 0.444 | 0.546 · 0.145 |
| **six-head CNN, SGD, MGDA-LN** | 0.494 · 0.376 | 0.458 · 0.004 | 0.465 · 0.483 | 0.492 · 0.095 |
| **six-head CNN, SGD, MGDA-LGN** | 0.428 · 0.434 | 0.450 · 0.005 | 0.481 · 0.483 | 0.495 · 0.112 |
| **six-head CNN, SGD, SVD-PGA** | 0.493 · 0.363 | 0.486 · 0.005 | 0.487 · 0.459 | 0.514 · 0.143 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.495 · 0.442 | 0.498 · 0.006 | 0.501 · 0.480 | 0.514 · 0.158 |
| **six-head CNN, SGD, UPGrad** | 0.507 · 0.518 | 0.363 · 0.005 | 0.499 · 0.540 | 0.477 · 0.114 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.679 [0.664, 0.692] | 0.847 [0.839, 0.855] | 0.750 [0.738, 0.762] | 0.573 · 0.869 | 0.678 · 0.850 | 0.738 · 0.905 | 0.662 · 0.761 | 0.718 · 0.887 |
| **six-head CNN, SGD, MGDA** | 0.703 [0.691, 0.715] | 0.856 [0.848, 0.864] | 0.767 [0.755, 0.778] | 0.666 · 0.828 | 0.691 · 0.866 | 0.752 · 0.904 | 0.671 · 0.786 | 0.733 · 0.875 |
| **six-head CNN, SGD, MGDA-GN** | 0.695 [0.686, 0.704] | 0.836 [0.825, 0.847] | 0.749 [0.739, 0.759] | 0.670 · 0.828 | 0.676 · 0.842 | 0.752 · 0.905 | 0.642 · 0.782 | 0.740 · 0.878 |
| **six-head CNN, SGD, MGDA-LN** | 0.674 [0.660, 0.688] | 0.838 [0.828, 0.847] | 0.740 [0.727, 0.754] | 0.642 · 0.851 | 0.683 · 0.855 | 0.725 · 0.900 | 0.673 · 0.780 | 0.677 · 0.867 |
| **six-head CNN, SGD, MGDA-LGN** | 0.695 [0.684, 0.707] | 0.849 [0.841, 0.858] | 0.762 [0.753, 0.772] | 0.646 · 0.843 | 0.679 · 0.864 | 0.770 · 0.915 | 0.667 · 0.801 | 0.713 · 0.880 |
| **six-head CNN, SGD, SVD-PGA** | 0.695 [0.683, 0.707] | 0.853 [0.847, 0.859] | 0.761 [0.751, 0.770] | 0.681 · 0.850 | 0.684 · 0.864 | 0.757 · 0.908 | 0.665 · 0.790 | 0.710 · 0.880 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.705 [0.692, 0.718] | 0.849 [0.840, 0.859] | 0.759 [0.749, 0.769] | 0.677 · 0.819 | 0.711 · 0.868 | 0.759 · 0.911 | 0.673 · 0.795 | 0.712 · 0.880 |
| **six-head CNN, SGD, UPGrad** | 0.676 [0.662, 0.690] | 0.843 [0.837, 0.850] | 0.740 [0.730, 0.750] | 0.670 · 0.813 | 0.676 · 0.863 | 0.691 · 0.903 | 0.662 · 0.797 | 0.691 · 0.870 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.488 · 0.536 | 0.549 · 0.961 | 0.558 · 0.456 | 0.486 · 0.683 |
| **six-head CNN, SGD, MGDA** | 0.501 · 0.530 | 0.549 · 0.966 | 0.544 · 0.477 | 0.498 · 0.708 |
| **six-head CNN, SGD, MGDA-GN** | 0.496 · 0.518 | 0.541 · 0.961 | 0.517 · 0.390 | 0.477 · 0.711 |
| **six-head CNN, SGD, MGDA-LN** | 0.473 · 0.507 | 0.537 · 0.961 | 0.527 · 0.424 | 0.480 · 0.694 |
| **six-head CNN, SGD, MGDA-LGN** | 0.485 · 0.551 | 0.545 · 0.961 | 0.555 · 0.467 | 0.497 · 0.681 |
| **six-head CNN, SGD, SVD-PGA** | 0.479 · 0.550 | 0.490 · 0.969 | 0.525 · 0.447 | 0.504 · 0.688 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.498 · 0.549 | 0.498 · 0.972 | 0.523 · 0.423 | 0.520 · 0.705 |
| **six-head CNN, SGD, UPGrad** | 0.482 · 0.527 | 0.494 · 0.966 | 0.516 · 0.364 | 0.472 · 0.697 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.585 [0.569, 0.602] | 0.631 [0.609, 0.658] | 0.632 [0.616, 0.648] | 0.515 · 0.728 | 0.567 · 0.586 | 0.615 · 0.768 | 0.555 · 0.515 | 0.646 · 0.668 |
| **six-head CNN, SGD, MGDA** | 0.609 [0.595, 0.624] | 0.658 [0.638, 0.684] | 0.658 [0.642, 0.675] | 0.591 · 0.710 | 0.596 · 0.652 | 0.655 · 0.799 | 0.562 · 0.551 | 0.633 · 0.595 |
| **six-head CNN, SGD, MGDA-GN** | 0.596 [0.584, 0.607] | 0.655 [0.639, 0.675] | 0.651 [0.639, 0.663] | 0.597 · 0.748 | 0.578 · 0.660 | 0.655 · 0.775 | 0.514 · 0.576 | 0.638 · 0.601 |
| **six-head CNN, SGD, MGDA-LN** | 0.583 [0.566, 0.601] | 0.631 [0.608, 0.657] | 0.633 [0.615, 0.651] | 0.568 · 0.732 | 0.596 · 0.676 | 0.616 · 0.737 | 0.554 · 0.528 | 0.626 · 0.567 |
| **six-head CNN, SGD, MGDA-LGN** | 0.610 [0.597, 0.624] | 0.649 [0.630, 0.673] | 0.660 [0.647, 0.673] | 0.579 · 0.728 | 0.584 · 0.689 | 0.695 · 0.793 | 0.562 · 0.566 | 0.628 · 0.592 |
| **six-head CNN, SGD, SVD-PGA** | 0.601 [0.588, 0.616] | 0.650 [0.633, 0.670] | 0.657 [0.643, 0.671] | 0.616 · 0.748 | 0.578 · 0.611 | 0.666 · 0.794 | 0.548 · 0.572 | 0.619 · 0.623 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.606 [0.591, 0.621] | 0.654 [0.636, 0.678] | 0.653 [0.639, 0.668] | 0.597 · 0.733 | 0.621 · 0.662 | 0.662 · 0.795 | 0.539 · 0.558 | 0.618 · 0.610 |
| **six-head CNN, SGD, UPGrad** | 0.566 [0.548, 0.582] | 0.627 [0.611, 0.648] | 0.616 [0.600, 0.632] | 0.594 · 0.709 | 0.578 · 0.628 | 0.540 · 0.768 | 0.510 · 0.531 | 0.625 · 0.626 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.488 · 0.536 | 0.558 · 0.456 | 0.486 · 0.683 |
| **six-head CNN, SGD, MGDA** | 0.501 · 0.530 | 0.544 · 0.477 | 0.498 · 0.708 |
| **six-head CNN, SGD, MGDA-GN** | 0.496 · 0.518 | 0.517 · 0.390 | 0.477 · 0.711 |
| **six-head CNN, SGD, MGDA-LN** | 0.473 · 0.507 | 0.527 · 0.424 | 0.480 · 0.694 |
| **six-head CNN, SGD, MGDA-LGN** | 0.485 · 0.551 | 0.555 · 0.467 | 0.497 · 0.681 |
| **six-head CNN, SGD, SVD-PGA** | 0.479 · 0.550 | 0.525 · 0.447 | 0.504 · 0.688 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.498 · 0.549 | 0.523 · 0.423 | 0.520 · 0.705 |
| **six-head CNN, SGD, UPGrad** | 0.482 · 0.527 | 0.516 · 0.364 | 0.472 · 0.697 |
