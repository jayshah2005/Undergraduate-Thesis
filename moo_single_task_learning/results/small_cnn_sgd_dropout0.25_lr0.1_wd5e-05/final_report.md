# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.1_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.706 [0.690, 0.722] | 0.772 [0.758, 0.787] | 0.900 [0.893, 0.908] | 0.720 · 0.796 | 0.715 · 0.819 | 0.725 · 0.719 | 0.760 · 0.842 | 0.610 · 0.822 |
| **six-head CNN, SGD, MGDA** | 0.846 [0.829, 0.862] | 0.883 [0.866, 0.900] | 0.942 [0.934, 0.949] | 0.615 · 0.717 | 0.845 · 0.938 | 0.985 · 0.993 | 0.895 · 0.933 | 0.890 · 0.954 |
| **six-head CNN, SGD, MGDA-GN** | 0.804 [0.788, 0.820] | 0.823 [0.806, 0.841] | 0.926 [0.916, 0.935] | 0.600 · 0.622 | 0.940 · 0.984 | 0.995 · 0.998 | 0.675 · 0.945 | 0.810 · 0.877 |
| **six-head CNN, SGD, MGDA-LN** | 0.872 [0.856, 0.888] | 0.904 [0.887, 0.919] | 0.951 [0.942, 0.960] | 0.625 · 0.699 | 0.925 · 0.977 | 0.990 · 0.997 | 0.945 · 0.968 | 0.875 · 0.913 |
| **six-head CNN, SGD, MGDA-LGN** | 0.804 [0.786, 0.822] | 0.853 [0.837, 0.871] | 0.933 [0.924, 0.941] | 0.545 · 0.613 | 0.965 · 0.989 | 0.985 · 0.996 | 0.775 · 0.891 | 0.750 · 0.804 |
| **six-head CNN, SGD, SVD-PGA** | 0.773 [0.758, 0.788] | 0.834 [0.820, 0.850] | 0.915 [0.906, 0.924] | 0.460 · 0.602 | 0.960 · 0.971 | 0.950 · 0.981 | 0.930 · 0.968 | 0.565 · 0.755 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.824 [0.809, 0.840] | 0.870 [0.852, 0.887] | 0.929 [0.919, 0.939] | 0.525 · 0.587 | 0.870 · 0.954 | 0.955 · 0.988 | 0.925 · 0.931 | 0.845 · 0.925 |
| **six-head CNN, SGD, UPGrad** | 0.881 [0.865, 0.896] | 0.937 [0.925, 0.949] | 0.974 [0.969, 0.978] | 0.605 · 0.694 | 0.955 · 0.984 | 0.995 · 1.000 | 0.945 · 0.968 | 0.905 · 0.983 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.558 [0.544, 0.572] | 0.460 [0.436, 0.496] | 0.618 [0.601, 0.633] | 0.550 · 0.612 | 0.519 · 0.538 | 0.495 · 0.438 | 0.527 · 0.247 | 0.531 · 0.338 |
| **six-head CNN, SGD, MGDA** | 0.631 [0.612, 0.649] | 0.478 [0.448, 0.515] | 0.677 [0.659, 0.694] | 0.566 · 0.564 | 0.686 · 0.621 | 0.551 · 0.571 | 0.539 · 0.306 | 0.689 · 0.384 |
| **six-head CNN, SGD, MGDA-GN** | 0.622 [0.606, 0.638] | 0.502 [0.475, 0.535] | 0.684 [0.665, 0.701] | 0.690 · 0.579 | 0.695 · 0.616 | 0.512 · 0.573 | 0.515 · 0.267 | 0.614 · 0.430 |
| **six-head CNN, SGD, MGDA-LN** | 0.627 [0.611, 0.641] | 0.471 [0.453, 0.497] | 0.673 [0.660, 0.687] | 0.672 · 0.545 | 0.701 · 0.545 | 0.468 · 0.420 | 0.515 · 0.258 | 0.671 · 0.379 |
| **six-head CNN, SGD, MGDA-LGN** | 0.543 [0.523, 0.562] | 0.452 [0.430, 0.485] | 0.616 [0.597, 0.635] | 0.470 · 0.475 | 0.701 · 0.642 | 0.500 · 0.403 | 0.470 · 0.221 | 0.533 · 0.394 |
| **six-head CNN, SGD, SVD-PGA** | 0.608 [0.596, 0.619] | 0.484 [0.465, 0.509] | 0.669 [0.657, 0.679] | 0.678 · 0.550 | 0.701 · 0.618 | 0.500 · 0.461 | 0.533 · 0.257 | 0.662 · 0.383 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.618 [0.605, 0.630] | 0.498 [0.473, 0.525] | 0.667 [0.651, 0.682] | 0.689 · 0.582 | 0.701 · 0.636 | 0.500 · 0.438 | 0.550 · 0.231 | 0.683 · 0.376 |
| **six-head CNN, SGD, UPGrad** | 0.663 [0.646, 0.681] | 0.528 [0.502, 0.560] | 0.714 [0.700, 0.728] | 0.649 · 0.617 | 0.701 · 0.566 | 0.554 · 0.519 | 0.500 · 0.214 | 0.690 · 0.416 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.601 · 0.544 | 0.473 · 0.487 | 0.485 · 0.115 |
| **six-head CNN, SGD, MGDA** | 0.609 · 0.462 | 0.440 · 0.531 | 0.572 · 0.197 |
| **six-head CNN, SGD, MGDA-GN** | 0.482 · 0.525 | 0.561 · 0.547 | 0.496 · 0.088 |
| **six-head CNN, SGD, MGDA-LN** | 0.568 · 0.473 | 0.427 · 0.502 | 0.496 · 0.112 |
| **six-head CNN, SGD, MGDA-LGN** | 0.499 · 0.481 | 0.425 · 0.506 | 0.486 · 0.124 |
| **six-head CNN, SGD, SVD-PGA** | 0.509 · 0.443 | 0.427 · 0.538 | 0.493 · 0.123 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.535 · 0.408 | 0.442 · 0.576 | 0.489 · 0.099 |
| **six-head CNN, SGD, UPGrad** | 0.585 · 0.506 | 0.557 · 0.579 | 0.518 · 0.111 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.624 [0.610, 0.636] | 0.443 [0.419, 0.480] | 0.703 [0.689, 0.716] | 0.602 · 0.609 | 0.676 · 0.536 | 0.496 · 0.311 | 0.555 · 0.244 | 0.652 · 0.332 |
| **six-head CNN, SGD, MGDA** | 0.688 [0.668, 0.705] | 0.436 [0.411, 0.474] | 0.749 [0.734, 0.765] | 0.684 · 0.557 | 0.775 · 0.616 | 0.571 · 0.567 | 0.548 · 0.180 | 0.763 · 0.382 |
| **six-head CNN, SGD, MGDA-GN** | 0.678 [0.663, 0.692] | 0.490 [0.464, 0.523] | 0.761 [0.748, 0.774] | 0.765 · 0.561 | 0.787 · 0.614 | 0.514 · 0.568 | 0.562 · 0.259 | 0.687 · 0.417 |
| **six-head CNN, SGD, MGDA-LN** | 0.692 [0.677, 0.706] | 0.461 [0.442, 0.486] | 0.763 [0.752, 0.774] | 0.761 · 0.526 | 0.791 · 0.544 | 0.511 · 0.407 | 0.562 · 0.249 | 0.744 · 0.379 |
| **six-head CNN, SGD, MGDA-LGN** | 0.587 [0.570, 0.605] | 0.349 [0.335, 0.369] | 0.666 [0.649, 0.682] | 0.592 · 0.457 | 0.776 · 0.635 | 0.500 · 0.394 | 0.446 · 0.114 | 0.603 · 0.394 |
| **six-head CNN, SGD, SVD-PGA** | 0.676 [0.664, 0.686] | 0.463 [0.443, 0.489] | 0.739 [0.728, 0.748] | 0.761 · 0.540 | 0.791 · 0.603 | 0.500 · 0.456 | 0.627 · 0.250 | 0.725 · 0.373 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.662 [0.650, 0.674] | 0.462 [0.438, 0.490] | 0.729 [0.716, 0.742] | 0.780 · 0.582 | 0.666 · 0.552 | 0.500 · 0.436 | 0.639 · 0.229 | 0.742 · 0.366 |
| **six-head CNN, SGD, UPGrad** | 0.701 [0.685, 0.718] | 0.457 [0.434, 0.487] | 0.761 [0.747, 0.775] | 0.750 · 0.612 | 0.728 · 0.415 | 0.571 · 0.467 | 0.497 · 0.182 | 0.769 · 0.411 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.601 · 0.544 | 0.416 · 0.011 | 0.473 · 0.487 | 0.485 · 0.115 |
| **six-head CNN, SGD, MGDA** | 0.609 · 0.462 | 0.462 · 0.008 | 0.440 · 0.531 | 0.572 · 0.197 |
| **six-head CNN, SGD, MGDA-GN** | 0.482 · 0.525 | 0.500 · 0.007 | 0.561 · 0.547 | 0.496 · 0.088 |
| **six-head CNN, SGD, MGDA-LN** | 0.568 · 0.473 | 0.496 · 0.004 | 0.427 · 0.502 | 0.496 · 0.112 |
| **six-head CNN, SGD, MGDA-LGN** | 0.499 · 0.481 | 0.390 · 0.008 | 0.425 · 0.506 | 0.486 · 0.124 |
| **six-head CNN, SGD, SVD-PGA** | 0.509 · 0.443 | 0.486 · 0.004 | 0.427 · 0.538 | 0.493 · 0.123 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.535 · 0.408 | 0.424 · 0.004 | 0.442 · 0.576 | 0.489 · 0.099 |
| **six-head CNN, SGD, UPGrad** | 0.585 · 0.506 | 0.450 · 0.009 | 0.557 · 0.579 | 0.518 · 0.111 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.577 [0.562, 0.591] | 0.750 [0.735, 0.764] | 0.627 [0.611, 0.642] | 0.653 · 0.854 | 0.644 · 0.842 | 0.521 · 0.766 | 0.646 · 0.739 | 0.500 · 0.650 |
| **six-head CNN, SGD, MGDA** | 0.668 [0.655, 0.682] | 0.828 [0.819, 0.837] | 0.730 [0.719, 0.740] | 0.614 · 0.816 | 0.681 · 0.867 | 0.682 · 0.860 | 0.658 · 0.773 | 0.684 · 0.857 |
| **six-head CNN, SGD, MGDA-GN** | 0.657 [0.641, 0.673] | 0.832 [0.822, 0.843] | 0.738 [0.724, 0.750] | 0.605 · 0.839 | 0.682 · 0.848 | 0.673 · 0.905 | 0.671 · 0.795 | 0.698 · 0.866 |
| **six-head CNN, SGD, MGDA-LN** | 0.665 [0.650, 0.680] | 0.830 [0.820, 0.840] | 0.734 [0.720, 0.747] | 0.626 · 0.835 | 0.678 · 0.850 | 0.699 · 0.904 | 0.658 · 0.790 | 0.683 · 0.873 |
| **six-head CNN, SGD, MGDA-LGN** | 0.658 [0.641, 0.674] | 0.832 [0.824, 0.841] | 0.722 [0.710, 0.734] | 0.574 · 0.844 | 0.669 · 0.867 | 0.666 · 0.875 | 0.613 · 0.776 | 0.708 · 0.851 |
| **six-head CNN, SGD, SVD-PGA** | 0.630 [0.615, 0.647] | 0.821 [0.808, 0.835] | 0.718 [0.705, 0.731] | 0.598 · 0.821 | 0.638 · 0.884 | 0.673 · 0.911 | 0.650 · 0.790 | 0.643 · 0.832 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.692 [0.677, 0.706] | 0.845 [0.835, 0.856] | 0.752 [0.739, 0.764] | 0.656 · 0.852 | 0.681 · 0.859 | 0.787 · 0.913 | 0.700 · 0.823 | 0.694 · 0.864 |
| **six-head CNN, SGD, UPGrad** | 0.700 [0.687, 0.716] | 0.846 [0.837, 0.856] | 0.759 [0.749, 0.770] | 0.646 · 0.849 | 0.694 · 0.871 | 0.787 · 0.895 | 0.644 · 0.783 | 0.728 · 0.875 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.477 · 0.528 | 0.487 · 0.942 | 0.465 · 0.317 | 0.469 · 0.685 |
| **six-head CNN, SGD, MGDA** | 0.523 · 0.551 | 0.492 · 0.949 | 0.508 · 0.364 | 0.491 · 0.691 |
| **six-head CNN, SGD, MGDA-GN** | 0.478 · 0.506 | 0.541 · 0.957 | 0.499 · 0.379 | 0.427 · 0.659 |
| **six-head CNN, SGD, MGDA-LN** | 0.477 · 0.528 | 0.494 · 0.950 | 0.543 · 0.407 | 0.444 · 0.687 |
| **six-head CNN, SGD, MGDA-LGN** | 0.512 · 0.570 | 0.481 · 0.961 | 0.561 · 0.468 | 0.469 · 0.647 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.537 | 0.539 · 0.957 | 0.537 · 0.395 | 0.417 · 0.680 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.471 · 0.504 | 0.572 · 0.962 | 0.520 · 0.446 | 0.580 · 0.734 |
| **six-head CNN, SGD, UPGrad** | 0.494 · 0.523 | 0.543 · 0.943 | 0.561 · 0.456 | 0.536 · 0.724 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.521 [0.504, 0.538] | 0.568 [0.546, 0.594] | 0.538 [0.520, 0.555] | 0.561 · 0.697 | 0.551 · 0.601 | 0.535 · 0.705 | 0.580 · 0.584 | 0.500 · 0.503 |
| **six-head CNN, SGD, MGDA** | 0.610 [0.594, 0.624] | 0.631 [0.615, 0.651] | 0.613 [0.598, 0.629] | 0.592 · 0.729 | 0.577 · 0.659 | 0.665 · 0.624 | 0.549 · 0.526 | 0.631 · 0.546 |
| **six-head CNN, SGD, MGDA-GN** | 0.541 [0.523, 0.560] | 0.612 [0.595, 0.638] | 0.619 [0.602, 0.637] | 0.480 · 0.671 | 0.586 · 0.631 | 0.519 · 0.722 | 0.546 · 0.543 | 0.649 · 0.632 |
| **six-head CNN, SGD, MGDA-LN** | 0.569 [0.552, 0.587] | 0.621 [0.600, 0.650] | 0.621 [0.603, 0.640] | 0.554 · 0.672 | 0.582 · 0.647 | 0.559 · 0.778 | 0.549 · 0.543 | 0.632 · 0.624 |
| **six-head CNN, SGD, MGDA-LGN** | 0.553 [0.531, 0.574] | 0.593 [0.569, 0.618] | 0.588 [0.569, 0.605] | 0.565 · 0.702 | 0.553 · 0.635 | 0.493 · 0.651 | 0.510 · 0.528 | 0.543 · 0.526 |
| **six-head CNN, SGD, SVD-PGA** | 0.523 [0.504, 0.541] | 0.582 [0.561, 0.611] | 0.594 [0.577, 0.611] | 0.492 · 0.658 | 0.596 · 0.683 | 0.500 · 0.783 | 0.496 · 0.568 | 0.611 · 0.499 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.601 [0.585, 0.617] | 0.649 [0.629, 0.671] | 0.651 [0.634, 0.669] | 0.565 · 0.724 | 0.577 · 0.590 | 0.711 · 0.783 | 0.592 · 0.656 | 0.641 · 0.630 |
| **six-head CNN, SGD, UPGrad** | 0.612 [0.595, 0.628] | 0.656 [0.633, 0.685] | 0.652 [0.638, 0.667] | 0.590 · 0.703 | 0.586 · 0.655 | 0.711 · 0.752 | 0.497 · 0.532 | 0.671 · 0.646 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.477 · 0.528 | 0.465 · 0.317 | 0.469 · 0.685 |
| **six-head CNN, SGD, MGDA** | 0.523 · 0.551 | 0.508 · 0.364 | 0.491 · 0.691 |
| **six-head CNN, SGD, MGDA-GN** | 0.478 · 0.506 | 0.499 · 0.379 | 0.427 · 0.659 |
| **six-head CNN, SGD, MGDA-LN** | 0.477 · 0.528 | 0.543 · 0.407 | 0.444 · 0.687 |
| **six-head CNN, SGD, MGDA-LGN** | 0.512 · 0.570 | 0.561 · 0.468 | 0.469 · 0.647 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.537 | 0.537 · 0.395 | 0.417 · 0.680 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.471 · 0.504 | 0.520 · 0.446 | 0.580 · 0.734 |
| **six-head CNN, SGD, UPGrad** | 0.494 · 0.523 | 0.561 · 0.456 | 0.536 · 0.724 |
