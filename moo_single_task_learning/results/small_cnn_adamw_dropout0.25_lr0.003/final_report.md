# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2
- six-head CNN, AdamW, MGDA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, UPGrad: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.881 [0.867, 0.894] | 0.947 [0.933, 0.961] | 0.979 [0.975, 0.983] | 0.555 · 0.655 | 0.965 · 0.997 | 0.980 · 0.965 | 0.950 · 0.991 | 0.955 · 0.996 |
| **six-head CNN, AdamW, MGDA** | 0.823 [0.805, 0.840] | 0.881 [0.863, 0.898] | 0.946 [0.937, 0.954] | 0.675 · 0.658 | 0.885 · 0.960 | 0.930 · 0.988 | 0.765 · 0.855 | 0.860 · 0.910 |
| **six-head CNN, AdamW, MGDA-GN** | 0.798 [0.785, 0.810] | 0.900 [0.885, 0.915] | 0.953 [0.946, 0.960] | 0.500 · 0.740 | 0.930 · 0.958 | 0.965 · 0.989 | 0.975 · 0.988 | 0.620 · 0.707 |
| **six-head CNN, AdamW, MGDA-LN** | 0.811 [0.799, 0.823] | 0.922 [0.910, 0.934] | 0.965 [0.960, 0.970] | 0.290 · 0.551 | 0.980 · 0.995 | 0.940 · 0.967 | 0.970 · 0.994 | 0.880 · 0.962 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.843 [0.826, 0.859] | 0.900 [0.886, 0.917] | 0.954 [0.947, 0.961] | 0.685 · 0.760 | 0.920 · 0.966 | 0.975 · 0.996 | 0.870 · 0.960 | 0.765 · 0.801 |
| **six-head CNN, AdamW, SVD-PGA** | 0.798 [0.783, 0.813] | 0.854 [0.838, 0.871] | 0.922 [0.913, 0.931] | 0.710 · 0.711 | 0.825 · 0.917 | 0.899 · 0.947 | 0.980 · 0.971 | 0.575 · 0.741 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.866 [0.850, 0.881] | 0.884 [0.869, 0.899] | 0.935 [0.926, 0.943] | 0.610 · 0.601 | 0.970 · 0.996 | 0.980 · 0.978 | 0.960 · 0.970 | 0.810 · 0.932 |
| **six-head CNN, AdamW, UPGrad** | 0.877 [0.863, 0.890] | 0.946 [0.936, 0.954] | 0.977 [0.973, 0.980] | 0.620 · 0.647 | 0.965 · 0.987 | 0.995 · 0.999 | 0.895 · 0.981 | 0.910 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.632 [0.615, 0.648] | 0.504 [0.482, 0.531] | 0.679 [0.665, 0.694] | 0.666 · 0.566 | 0.709 · 0.634 | 0.567 · 0.571 | 0.533 · 0.273 | 0.701 · 0.444 |
| **six-head CNN, AdamW, MGDA** | 0.629 [0.614, 0.643] | 0.496 [0.478, 0.519] | 0.668 [0.653, 0.682] | 0.638 · 0.555 | 0.701 · 0.583 | 0.500 · 0.538 | 0.538 · 0.249 | 0.651 · 0.397 |
| **six-head CNN, AdamW, MGDA-GN** | 0.603 [0.584, 0.623] | 0.445 [0.417, 0.480] | 0.621 [0.600, 0.642] | 0.498 · 0.550 | 0.703 · 0.592 | 0.531 · 0.438 | 0.515 · 0.216 | 0.648 · 0.425 |
| **six-head CNN, AdamW, MGDA-LN** | 0.613 [0.598, 0.628] | 0.475 [0.454, 0.504] | 0.647 [0.635, 0.659] | 0.590 · 0.548 | 0.701 · 0.621 | 0.551 · 0.544 | 0.529 · 0.268 | 0.706 · 0.422 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.614 [0.596, 0.632] | 0.499 [0.477, 0.523] | 0.645 [0.630, 0.660] | 0.619 · 0.538 | 0.709 · 0.643 | 0.530 · 0.466 | 0.506 · 0.183 | 0.583 · 0.422 |
| **six-head CNN, AdamW, SVD-PGA** | 0.659 [0.646, 0.672] | 0.504 [0.484, 0.530] | 0.708 [0.695, 0.719] | 0.666 · 0.528 | 0.703 · 0.593 | 0.729 · 0.622 | 0.497 · 0.260 | 0.635 · 0.457 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.586 [0.568, 0.603] | 0.444 [0.430, 0.467] | 0.643 [0.630, 0.657] | 0.545 · 0.454 | 0.701 · 0.640 | 0.509 · 0.435 | 0.522 · 0.177 | 0.623 · 0.393 |
| **six-head CNN, AdamW, UPGrad** | 0.652 [0.633, 0.669] | 0.513 [0.484, 0.545] | 0.676 [0.657, 0.695] | 0.672 · 0.597 | 0.701 · 0.657 | 0.608 · 0.447 | 0.536 · 0.209 | 0.688 · 0.434 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.521 · 0.514 | 0.449 · 0.553 | 0.493 · 0.124 |
| **six-head CNN, AdamW, MGDA** | 0.592 · 0.529 | 0.458 · 0.537 | 0.531 · 0.135 |
| **six-head CNN, AdamW, MGDA-GN** | 0.538 · 0.488 | 0.542 · 0.516 | 0.501 · 0.110 |
| **six-head CNN, AdamW, MGDA-LN** | 0.512 · 0.488 | 0.433 · 0.543 | 0.477 · 0.116 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.483 · 0.469 | 0.540 · 0.585 | 0.537 · 0.123 |
| **six-head CNN, AdamW, SVD-PGA** | 0.530 · 0.523 | 0.492 · 0.519 | 0.489 · 0.121 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.490 · 0.492 | 0.431 · 0.487 | 0.527 · 0.116 |
| **six-head CNN, AdamW, UPGrad** | 0.545 · 0.571 | 0.449 · 0.572 | 0.532 · 0.170 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.702 [0.687, 0.718] | 0.481 [0.458, 0.510] | 0.737 [0.722, 0.752] | 0.761 · 0.558 | 0.799 · 0.624 | 0.582 · 0.566 | 0.627 · 0.259 | 0.756 · 0.411 |
| **six-head CNN, AdamW, MGDA** | 0.670 [0.655, 0.684] | 0.469 [0.451, 0.492] | 0.718 [0.704, 0.731] | 0.741 · 0.551 | 0.791 · 0.568 | 0.415 · 0.272 | 0.574 · 0.239 | 0.726 · 0.397 |
| **six-head CNN, AdamW, MGDA-GN** | 0.682 [0.664, 0.699] | 0.430 [0.402, 0.463] | 0.720 [0.703, 0.736] | 0.646 · 0.534 | 0.795 · 0.580 | 0.564 · 0.435 | 0.562 · 0.206 | 0.743 · 0.423 |
| **six-head CNN, AdamW, MGDA-LN** | 0.691 [0.676, 0.706] | 0.453 [0.431, 0.481] | 0.708 [0.698, 0.718] | 0.708 · 0.534 | 0.791 · 0.608 | 0.571 · 0.519 | 0.613 · 0.252 | 0.786 · 0.417 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.668 [0.653, 0.685] | 0.474 [0.449, 0.499] | 0.702 [0.686, 0.717] | 0.715 · 0.518 | 0.788 · 0.634 | 0.533 · 0.386 | 0.556 · 0.164 | 0.642 · 0.409 |
| **six-head CNN, AdamW, SVD-PGA** | 0.747 [0.734, 0.758] | 0.493 [0.475, 0.522] | 0.784 [0.773, 0.794] | 0.750 · 0.515 | 0.795 · 0.586 | 0.798 · 0.611 | 0.576 · 0.245 | 0.745 · 0.456 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.655 [0.637, 0.671] | 0.418 [0.403, 0.441] | 0.718 [0.705, 0.731] | 0.640 · 0.434 | 0.780 · 0.631 | 0.517 · 0.403 | 0.609 · 0.164 | 0.700 · 0.388 |
| **six-head CNN, AdamW, UPGrad** | 0.730 [0.713, 0.748] | 0.504 [0.475, 0.536] | 0.761 [0.746, 0.776] | 0.765 · 0.596 | 0.787 · 0.651 | 0.671 · 0.444 | 0.608 · 0.203 | 0.770 · 0.428 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.521 · 0.514 | 0.486 · 0.004 | 0.449 · 0.553 | 0.493 · 0.124 |
| **six-head CNN, AdamW, MGDA** | 0.592 · 0.529 | 0.444 · 0.022 | 0.458 · 0.537 | 0.531 · 0.135 |
| **six-head CNN, AdamW, MGDA-GN** | 0.538 · 0.488 | 0.488 · 0.005 | 0.542 · 0.516 | 0.501 · 0.110 |
| **six-head CNN, AdamW, MGDA-LN** | 0.512 · 0.488 | 0.482 · 0.005 | 0.433 · 0.543 | 0.477 · 0.116 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.483 · 0.469 | 0.470 · 0.008 | 0.540 · 0.585 | 0.537 · 0.123 |
| **six-head CNN, AdamW, SVD-PGA** | 0.530 · 0.523 | 0.486 · 0.004 | 0.492 · 0.519 | 0.489 · 0.121 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.490 · 0.492 | 0.460 · 0.004 | 0.431 · 0.487 | 0.527 · 0.116 |
| **six-head CNN, AdamW, UPGrad** | 0.545 · 0.571 | 0.496 · 0.004 | 0.449 · 0.572 | 0.532 · 0.170 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.679 [0.666, 0.692] | 0.846 [0.839, 0.854] | 0.756 [0.746, 0.766] | 0.666 · 0.849 | 0.688 · 0.876 | 0.712 · 0.909 | 0.644 · 0.777 | 0.704 · 0.865 |
| **six-head CNN, AdamW, MGDA** | 0.635 [0.618, 0.651] | 0.813 [0.802, 0.825] | 0.713 [0.697, 0.728] | 0.670 · 0.845 | 0.634 · 0.836 | 0.707 · 0.893 | 0.648 · 0.779 | 0.551 · 0.837 |
| **six-head CNN, AdamW, MGDA-GN** | 0.687 [0.672, 0.702] | 0.830 [0.819, 0.843] | 0.735 [0.722, 0.748] | 0.652 · 0.845 | 0.677 · 0.853 | 0.740 · 0.915 | 0.669 · 0.783 | 0.709 · 0.860 |
| **six-head CNN, AdamW, MGDA-LN** | 0.692 [0.680, 0.704] | 0.856 [0.847, 0.865] | 0.760 [0.750, 0.770] | 0.650 · 0.824 | 0.684 · 0.869 | 0.755 · 0.918 | 0.679 · 0.802 | 0.700 · 0.881 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.658 [0.644, 0.672] | 0.834 [0.823, 0.845] | 0.739 [0.726, 0.752] | 0.655 · 0.871 | 0.692 · 0.874 | 0.652 · 0.905 | 0.662 · 0.760 | 0.672 · 0.772 |
| **six-head CNN, AdamW, SVD-PGA** | 0.696 [0.686, 0.707] | 0.848 [0.840, 0.855] | 0.758 [0.748, 0.766] | 0.689 · 0.861 | 0.691 · 0.852 | 0.779 · 0.919 | 0.658 · 0.791 | 0.696 · 0.862 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.697 [0.681, 0.713] | 0.845 [0.836, 0.854] | 0.754 [0.740, 0.766] | 0.600 · 0.875 | 0.679 · 0.854 | 0.763 · 0.903 | 0.677 · 0.807 | 0.703 · 0.839 |
| **six-head CNN, AdamW, UPGrad** | 0.693 [0.681, 0.706] | 0.846 [0.839, 0.854] | 0.750 [0.740, 0.759] | 0.650 · 0.802 | 0.684 · 0.848 | 0.768 · 0.912 | 0.669 · 0.780 | 0.708 · 0.878 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.488 · 0.545 | 0.492 · 0.949 | 0.519 · 0.404 | 0.483 · 0.694 |
| **six-head CNN, AdamW, MGDA** | 0.489 · 0.529 | 0.537 · 0.955 | 0.471 · 0.387 | 0.494 · 0.686 |
| **six-head CNN, AdamW, MGDA-GN** | 0.482 · 0.534 | 0.527 · 0.952 | 0.522 · 0.377 | 0.523 · 0.697 |
| **six-head CNN, AdamW, MGDA-LN** | 0.471 · 0.556 | 0.494 · 0.979 | 0.517 · 0.393 | 0.524 · 0.666 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.486 · 0.526 | 0.494 · 0.975 | 0.516 · 0.418 | 0.402 · 0.628 |
| **six-head CNN, AdamW, SVD-PGA** | 0.466 · 0.512 | 0.551 · 0.973 | 0.523 · 0.462 | 0.521 · 0.682 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.513 · 0.538 | 0.494 · 0.961 | 0.578 · 0.494 | 0.529 · 0.718 |
| **six-head CNN, AdamW, UPGrad** | 0.479 · 0.537 | 0.498 · 0.968 | 0.530 · 0.388 | 0.517 · 0.688 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.579 [0.563, 0.593] | 0.639 [0.621, 0.663] | 0.640 [0.625, 0.654] | 0.589 · 0.720 | 0.584 · 0.677 | 0.587 · 0.744 | 0.496 · 0.555 | 0.669 · 0.568 |
| **six-head CNN, AdamW, MGDA** | 0.550 [0.528, 0.569] | 0.612 [0.590, 0.636] | 0.600 [0.579, 0.621] | 0.594 · 0.709 | 0.543 · 0.627 | 0.645 · 0.780 | 0.534 · 0.566 | 0.478 · 0.585 |
| **six-head CNN, AdamW, MGDA-GN** | 0.599 [0.582, 0.617] | 0.639 [0.614, 0.665] | 0.634 [0.617, 0.650] | 0.576 · 0.728 | 0.606 · 0.702 | 0.637 · 0.788 | 0.554 · 0.544 | 0.639 · 0.569 |
| **six-head CNN, AdamW, MGDA-LN** | 0.579 [0.564, 0.594] | 0.636 [0.616, 0.662] | 0.647 [0.633, 0.661] | 0.548 · 0.702 | 0.578 · 0.628 | 0.662 · 0.804 | 0.514 · 0.540 | 0.606 · 0.600 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.551 [0.535, 0.567] | 0.597 [0.579, 0.622] | 0.626 [0.609, 0.645] | 0.560 · 0.710 | 0.590 · 0.669 | 0.489 · 0.732 | 0.562 · 0.531 | 0.619 · 0.545 |
| **six-head CNN, AdamW, SVD-PGA** | 0.607 [0.595, 0.620] | 0.637 [0.621, 0.660] | 0.650 [0.639, 0.662] | 0.612 · 0.747 | 0.585 · 0.652 | 0.686 · 0.797 | 0.555 · 0.550 | 0.643 · 0.561 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.630 [0.611, 0.648] | 0.648 [0.628, 0.675] | 0.651 [0.633, 0.668] | 0.590 · 0.759 | 0.607 · 0.671 | 0.693 · 0.770 | 0.560 · 0.593 | 0.603 · 0.518 |
| **six-head CNN, AdamW, UPGrad** | 0.604 [0.588, 0.619] | 0.635 [0.620, 0.654] | 0.636 [0.621, 0.650] | 0.577 · 0.692 | 0.578 · 0.594 | 0.685 · 0.775 | 0.547 · 0.542 | 0.655 · 0.621 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.488 · 0.545 | 0.519 · 0.404 | 0.483 · 0.694 |
| **six-head CNN, AdamW, MGDA** | 0.489 · 0.529 | 0.471 · 0.387 | 0.494 · 0.686 |
| **six-head CNN, AdamW, MGDA-GN** | 0.482 · 0.534 | 0.522 · 0.377 | 0.523 · 0.697 |
| **six-head CNN, AdamW, MGDA-LN** | 0.471 · 0.556 | 0.517 · 0.393 | 0.524 · 0.666 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.486 · 0.526 | 0.516 · 0.418 | 0.402 · 0.628 |
| **six-head CNN, AdamW, SVD-PGA** | 0.466 · 0.512 | 0.523 · 0.462 | 0.521 · 0.682 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.513 · 0.538 | 0.578 · 0.494 | 0.529 · 0.718 |
| **six-head CNN, AdamW, UPGrad** | 0.479 · 0.537 | 0.530 · 0.388 | 0.517 · 0.688 |
