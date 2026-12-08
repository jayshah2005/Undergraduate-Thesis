# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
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
| **six-head CNN, SGD, LS** | 0.900 [0.888, 0.912] | 0.956 [0.950, 0.961] | 0.976 [0.972, 0.979] | 0.615 · 0.628 | 0.975 · 0.997 | 0.985 · 1.000 | 0.935 · 0.988 | 0.990 · 1.000 |
| **six-head CNN, SGD, MGDA** | 0.872 [0.857, 0.887] | 0.931 [0.920, 0.942] | 0.968 [0.961, 0.973] | 0.570 · 0.623 | 0.885 · 0.950 | 0.990 · 0.999 | 0.930 · 0.969 | 0.985 · 0.996 |
| **six-head CNN, SGD, MGDA-GN** | 0.898 [0.883, 0.912] | 0.960 [0.953, 0.966] | 0.983 [0.980, 0.986] | 0.630 · 0.666 | 0.955 · 0.999 | 0.990 · 0.999 | 0.940 · 0.977 | 0.975 · 0.999 |
| **six-head CNN, SGD, MGDA-LN** | 0.882 [0.866, 0.897] | 0.941 [0.931, 0.950] | 0.973 [0.968, 0.978] | 0.680 · 0.688 | 0.955 · 0.990 | 0.985 · 1.000 | 0.865 · 0.967 | 0.925 · 0.980 |
| **six-head CNN, SGD, MGDA-LGN** | 0.883 [0.867, 0.897] | 0.950 [0.941, 0.958] | 0.978 [0.974, 0.982] | 0.610 · 0.649 | 0.950 · 0.992 | 0.990 · 1.000 | 0.900 · 0.952 | 0.965 · 0.990 |
| **six-head CNN, SGD, SVD-PGA** | 0.888 [0.872, 0.903] | 0.930 [0.919, 0.940] | 0.967 [0.961, 0.972] | 0.645 · 0.675 | 0.915 · 0.988 | 0.985 · 0.998 | 0.910 · 0.954 | 0.985 · 0.993 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.893 [0.878, 0.907] | 0.943 [0.934, 0.951] | 0.977 [0.973, 0.980] | 0.630 · 0.666 | 0.930 · 0.995 | 0.990 · 1.000 | 0.935 · 0.970 | 0.980 · 0.999 |
| **six-head CNN, SGD, UPGrad** | 0.888 [0.875, 0.901] | 0.955 [0.948, 0.961] | 0.979 [0.976, 0.982] | 0.600 · 0.625 | 0.945 · 0.994 | 0.980 · 0.997 | 0.970 · 0.989 | 0.945 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.622 [0.607, 0.637] | 0.474 [0.446, 0.506] | 0.655 [0.638, 0.670] | 0.686 · 0.553 | 0.701 · 0.646 | 0.505 · 0.494 | 0.562 · 0.293 | 0.695 · 0.439 |
| **six-head CNN, SGD, MGDA** | 0.571 [0.552, 0.591] | 0.380 [0.365, 0.406] | 0.599 [0.583, 0.617] | 0.440 · 0.352 | 0.693 · 0.563 | 0.544 · 0.480 | 0.511 · 0.230 | 0.608 · 0.445 |
| **six-head CNN, SGD, MGDA-GN** | 0.625 [0.605, 0.643] | 0.396 [0.375, 0.429] | 0.610 [0.590, 0.631] | 0.488 · 0.432 | 0.678 · 0.573 | 0.672 · 0.507 | 0.523 · 0.269 | 0.692 · 0.426 |
| **six-head CNN, SGD, MGDA-LN** | 0.626 [0.606, 0.646] | 0.467 [0.437, 0.505] | 0.656 [0.636, 0.676] | 0.582 · 0.552 | 0.693 · 0.628 | 0.544 · 0.453 | 0.556 · 0.216 | 0.687 · 0.477 |
| **six-head CNN, SGD, MGDA-LGN** | 0.629 [0.613, 0.645] | 0.451 [0.426, 0.482] | 0.665 [0.642, 0.686] | 0.488 · 0.495 | 0.678 · 0.608 | 0.706 · 0.537 | 0.518 · 0.248 | 0.688 · 0.465 |
| **six-head CNN, SGD, SVD-PGA** | 0.613 [0.596, 0.631] | 0.394 [0.373, 0.425] | 0.612 [0.591, 0.633] | 0.616 · 0.475 | 0.579 · 0.589 | 0.675 · 0.480 | 0.511 · 0.269 | 0.704 · 0.454 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.585 [0.567, 0.603] | 0.395 [0.373, 0.427] | 0.604 [0.585, 0.625] | 0.469 · 0.421 | 0.577 · 0.589 | 0.649 · 0.494 | 0.515 · 0.277 | 0.718 · 0.417 |
| **six-head CNN, SGD, UPGrad** | 0.626 [0.605, 0.646] | 0.487 [0.461, 0.520] | 0.682 [0.664, 0.699] | 0.649 · 0.558 | 0.705 · 0.595 | 0.532 · 0.488 | 0.541 · 0.327 | 0.677 · 0.433 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.511 · 0.488 | 0.451 · 0.532 | 0.498 · 0.131 |
| **six-head CNN, SGD, MGDA** | 0.508 · 0.469 | 0.435 · 0.418 | 0.526 · 0.104 |
| **six-head CNN, SGD, MGDA-GN** | 0.502 · 0.374 | 0.499 · 0.456 | 0.543 · 0.120 |
| **six-head CNN, SGD, MGDA-LN** | 0.504 · 0.447 | 0.503 · 0.530 | 0.515 · 0.164 |
| **six-head CNN, SGD, MGDA-LGN** | 0.495 · 0.514 | 0.486 · 0.467 | 0.543 · 0.152 |
| **six-head CNN, SGD, SVD-PGA** | 0.511 · 0.344 | 0.444 · 0.440 | 0.512 · 0.140 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.511 · 0.375 | 0.435 · 0.448 | 0.543 · 0.119 |
| **six-head CNN, SGD, UPGrad** | 0.489 · 0.484 | 0.472 · 0.526 | 0.523 · 0.160 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.690 [0.674, 0.704] | 0.459 [0.431, 0.492] | 0.735 [0.722, 0.747] | 0.762 · 0.549 | 0.791 · 0.634 | 0.521 · 0.484 | 0.648 · 0.282 | 0.759 · 0.431 |
| **six-head CNN, SGD, MGDA** | 0.628 [0.609, 0.647] | 0.333 [0.321, 0.353] | 0.672 [0.659, 0.686] | 0.453 · 0.251 | 0.783 · 0.550 | 0.602 · 0.476 | 0.591 · 0.218 | 0.654 · 0.443 |
| **six-head CNN, SGD, MGDA-GN** | 0.690 [0.671, 0.708] | 0.357 [0.339, 0.386] | 0.686 [0.671, 0.702] | 0.499 · 0.306 | 0.764 · 0.558 | 0.739 · 0.499 | 0.600 · 0.256 | 0.780 · 0.422 |
| **six-head CNN, SGD, MGDA-LN** | 0.695 [0.675, 0.713] | 0.450 [0.418, 0.488] | 0.732 [0.716, 0.747] | 0.671 · 0.517 | 0.761 · 0.611 | 0.602 · 0.446 | 0.623 · 0.201 | 0.758 · 0.472 |
| **six-head CNN, SGD, MGDA-LGN** | 0.707 [0.690, 0.723] | 0.433 [0.409, 0.465] | 0.741 [0.724, 0.758] | 0.582 · 0.458 | 0.734 · 0.590 | 0.776 · 0.528 | 0.606 · 0.235 | 0.770 · 0.461 |
| **six-head CNN, SGD, SVD-PGA** | 0.686 [0.668, 0.702] | 0.376 [0.353, 0.406] | 0.704 [0.688, 0.721] | 0.683 · 0.422 | 0.627 · 0.558 | 0.744 · 0.472 | 0.591 · 0.254 | 0.791 · 0.450 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.645 [0.627, 0.663] | 0.354 [0.335, 0.384] | 0.678 [0.663, 0.693] | 0.483 · 0.294 | 0.626 · 0.566 | 0.718 · 0.485 | 0.594 · 0.264 | 0.801 · 0.413 |
| **six-head CNN, SGD, UPGrad** | 0.698 [0.678, 0.718] | 0.467 [0.439, 0.501] | 0.746 [0.731, 0.761] | 0.732 · 0.532 | 0.790 · 0.580 | 0.571 · 0.479 | 0.618 · 0.312 | 0.759 · 0.428 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.511 · 0.488 | 0.486 · 0.005 | 0.451 · 0.532 | 0.498 · 0.131 |
| **six-head CNN, SGD, MGDA** | 0.508 · 0.469 | 0.430 · 0.004 | 0.435 · 0.418 | 0.526 · 0.104 |
| **six-head CNN, SGD, MGDA-GN** | 0.502 · 0.374 | 0.414 · 0.005 | 0.499 · 0.456 | 0.543 · 0.120 |
| **six-head CNN, SGD, MGDA-LN** | 0.504 · 0.447 | 0.464 · 0.005 | 0.503 · 0.530 | 0.515 · 0.164 |
| **six-head CNN, SGD, MGDA-LGN** | 0.495 · 0.514 | 0.436 · 0.005 | 0.486 · 0.467 | 0.543 · 0.152 |
| **six-head CNN, SGD, SVD-PGA** | 0.511 · 0.344 | 0.474 · 0.005 | 0.444 · 0.440 | 0.512 · 0.140 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.511 · 0.375 | 0.416 · 0.005 | 0.435 · 0.448 | 0.543 · 0.119 |
| **six-head CNN, SGD, UPGrad** | 0.489 · 0.484 | 0.488 · 0.004 | 0.472 · 0.526 | 0.523 · 0.160 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.707 [0.693, 0.722] | 0.846 [0.839, 0.854] | 0.767 [0.756, 0.777] | 0.676 · 0.803 | 0.681 · 0.868 | 0.779 · 0.908 | 0.681 · 0.775 | 0.715 · 0.875 |
| **six-head CNN, SGD, MGDA** | 0.682 [0.667, 0.697] | 0.841 [0.831, 0.850] | 0.749 [0.737, 0.760] | 0.638 · 0.853 | 0.683 · 0.852 | 0.699 · 0.887 | 0.673 · 0.783 | 0.740 · 0.886 |
| **six-head CNN, SGD, MGDA-GN** | 0.679 [0.668, 0.690] | 0.846 [0.840, 0.852] | 0.752 [0.743, 0.762] | 0.610 · 0.866 | 0.684 · 0.864 | 0.765 · 0.910 | 0.658 · 0.804 | 0.729 · 0.879 |
| **six-head CNN, SGD, MGDA-LN** | 0.688 [0.674, 0.702] | 0.844 [0.836, 0.852] | 0.756 [0.745, 0.767] | 0.643 · 0.833 | 0.700 · 0.872 | 0.742 · 0.902 | 0.679 · 0.798 | 0.718 · 0.862 |
| **six-head CNN, SGD, MGDA-LGN** | 0.697 [0.686, 0.707] | 0.850 [0.841, 0.859] | 0.763 [0.753, 0.773] | 0.673 · 0.814 | 0.680 · 0.860 | 0.732 · 0.903 | 0.665 · 0.803 | 0.742 · 0.883 |
| **six-head CNN, SGD, SVD-PGA** | 0.693 [0.683, 0.703] | 0.847 [0.838, 0.857] | 0.760 [0.751, 0.770] | 0.655 · 0.822 | 0.672 · 0.847 | 0.737 · 0.901 | 0.669 · 0.800 | 0.735 · 0.885 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.680 [0.670, 0.691] | 0.845 [0.839, 0.851] | 0.752 [0.743, 0.762] | 0.607 · 0.865 | 0.672 · 0.851 | 0.768 · 0.908 | 0.667 · 0.794 | 0.734 · 0.882 |
| **six-head CNN, SGD, UPGrad** | 0.698 [0.685, 0.711] | 0.852 [0.843, 0.862] | 0.766 [0.756, 0.775] | 0.678 · 0.854 | 0.672 · 0.845 | 0.739 · 0.912 | 0.663 · 0.809 | 0.750 · 0.881 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.492 · 0.549 | 0.500 · 0.949 | 0.541 · 0.461 | 0.540 · 0.728 |
| **six-head CNN, SGD, MGDA** | 0.494 · 0.558 | 0.584 · 0.961 | 0.513 · 0.406 | 0.477 · 0.671 |
| **six-head CNN, SGD, MGDA-GN** | 0.489 · 0.565 | 0.524 · 0.972 | 0.517 · 0.468 | 0.461 · 0.669 |
| **six-head CNN, SGD, MGDA-LN** | 0.506 · 0.581 | 0.539 · 0.965 | 0.517 · 0.475 | 0.489 · 0.706 |
| **six-head CNN, SGD, MGDA-LGN** | 0.500 · 0.555 | 0.498 · 0.965 | 0.528 · 0.452 | 0.477 · 0.698 |
| **six-head CNN, SGD, SVD-PGA** | 0.493 · 0.554 | 0.545 · 0.968 | 0.522 · 0.461 | 0.481 · 0.702 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.491 · 0.547 | 0.520 · 0.972 | 0.500 · 0.450 | 0.477 · 0.670 |
| **six-head CNN, SGD, UPGrad** | 0.491 · 0.539 | 0.537 · 0.965 | 0.523 · 0.482 | 0.514 · 0.699 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.608 [0.591, 0.626] | 0.667 [0.651, 0.686] | 0.663 [0.647, 0.679] | 0.607 · 0.736 | 0.556 · 0.631 | 0.693 · 0.774 | 0.560 · 0.552 | 0.615 · 0.610 |
| **six-head CNN, SGD, MGDA** | 0.575 [0.557, 0.593] | 0.636 [0.620, 0.660] | 0.646 [0.631, 0.661] | 0.546 · 0.723 | 0.591 · 0.631 | 0.583 · 0.729 | 0.546 · 0.561 | 0.638 · 0.653 |
| **six-head CNN, SGD, MGDA-GN** | 0.578 [0.566, 0.591] | 0.638 [0.625, 0.655] | 0.649 [0.635, 0.661] | 0.514 · 0.713 | 0.584 · 0.643 | 0.679 · 0.796 | 0.549 · 0.601 | 0.636 · 0.606 |
| **six-head CNN, SGD, MGDA-LN** | 0.597 [0.580, 0.615] | 0.658 [0.639, 0.680] | 0.660 [0.645, 0.675] | 0.547 · 0.712 | 0.614 · 0.678 | 0.646 · 0.752 | 0.568 · 0.616 | 0.676 · 0.681 |
| **six-head CNN, SGD, MGDA-LGN** | 0.598 [0.585, 0.613] | 0.653 [0.635, 0.675] | 0.656 [0.642, 0.670] | 0.594 · 0.730 | 0.578 · 0.640 | 0.618 · 0.757 | 0.555 · 0.585 | 0.659 · 0.615 |
| **six-head CNN, SGD, SVD-PGA** | 0.598 [0.586, 0.611] | 0.657 [0.638, 0.681] | 0.660 [0.647, 0.674] | 0.576 · 0.737 | 0.578 · 0.659 | 0.635 · 0.767 | 0.562 · 0.571 | 0.642 · 0.629 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.579 [0.568, 0.590] | 0.638 [0.623, 0.659] | 0.650 [0.636, 0.663] | 0.514 · 0.712 | 0.571 · 0.615 | 0.685 · 0.794 | 0.555 · 0.582 | 0.632 · 0.618 |
| **six-head CNN, SGD, UPGrad** | 0.602 [0.586, 0.619] | 0.657 [0.640, 0.677] | 0.662 [0.649, 0.676] | 0.605 · 0.748 | 0.578 · 0.671 | 0.645 · 0.793 | 0.533 · 0.579 | 0.663 · 0.637 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.492 · 0.549 | 0.541 · 0.461 | 0.540 · 0.728 |
| **six-head CNN, SGD, MGDA** | 0.494 · 0.558 | 0.513 · 0.406 | 0.477 · 0.671 |
| **six-head CNN, SGD, MGDA-GN** | 0.489 · 0.565 | 0.517 · 0.468 | 0.461 · 0.669 |
| **six-head CNN, SGD, MGDA-LN** | 0.506 · 0.581 | 0.517 · 0.475 | 0.489 · 0.706 |
| **six-head CNN, SGD, MGDA-LGN** | 0.500 · 0.555 | 0.528 · 0.452 | 0.477 · 0.698 |
| **six-head CNN, SGD, SVD-PGA** | 0.493 · 0.554 | 0.522 · 0.461 | 0.481 · 0.702 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.491 · 0.547 | 0.500 · 0.450 | 0.477 · 0.670 |
| **six-head CNN, SGD, UPGrad** | 0.491 · 0.539 | 0.523 · 0.482 | 0.514 · 0.699 |
