# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.890 [0.876, 0.903] | 0.923 [0.909, 0.937] | 0.960 [0.954, 0.966] | 0.615 · 0.687 | 0.945 · 0.952 | 0.985 · 0.999 | 0.985 · 0.975 | 0.920 · 0.995 |
| **six-head CNN, SGD, MGDA** | 0.846 [0.830, 0.862] | 0.899 [0.886, 0.913] | 0.954 [0.947, 0.961] | 0.615 · 0.647 | 0.880 · 0.964 | 0.960 · 0.994 | 0.835 · 0.923 | 0.940 · 0.998 |
| **six-head CNN, SGD, MGDA-GN** | 0.863 [0.848, 0.878] | 0.885 [0.870, 0.900] | 0.946 [0.938, 0.953] | 0.630 · 0.681 | 0.950 · 0.987 | 0.965 · 0.996 | 0.940 · 0.975 | 0.830 · 0.931 |
| **six-head CNN, SGD, MGDA-LN** | 0.859 [0.841, 0.877] | 0.932 [0.920, 0.944] | 0.964 [0.957, 0.971] | 0.620 · 0.676 | 0.950 · 0.992 | 0.975 · 0.993 | 0.840 · 0.954 | 0.910 · 0.966 |
| **six-head CNN, SGD, MGDA-LGN** | 0.851 [0.835, 0.867] | 0.930 [0.919, 0.941] | 0.969 [0.964, 0.974] | 0.630 · 0.720 | 0.940 · 0.988 | 0.944 · 0.992 | 0.830 · 0.964 | 0.910 · 0.990 |
| **six-head CNN, SGD, SVD-PGA** | 0.817 [0.800, 0.834] | 0.899 [0.886, 0.913] | 0.952 [0.944, 0.959] | 0.625 · 0.715 | 0.945 · 0.991 | 0.995 · 0.997 | 0.670 · 0.764 | 0.850 · 0.921 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.855 [0.841, 0.868] | 0.903 [0.890, 0.915] | 0.948 [0.940, 0.955] | 0.665 · 0.685 | 0.975 · 0.995 | 0.980 · 0.989 | 0.775 · 0.921 | 0.880 · 0.971 |
| **six-head CNN, SGD, UPGrad** | 0.897 [0.884, 0.910] | 0.951 [0.940, 0.961] | 0.978 [0.974, 0.983] | 0.595 · 0.666 | 0.980 · 0.993 | 0.980 · 1.000 | 0.960 · 0.983 | 0.970 · 0.992 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.608 [0.595, 0.620] | 0.493 [0.470, 0.521] | 0.673 [0.661, 0.685] | 0.637 · 0.584 | 0.701 · 0.603 | 0.500 · 0.581 | 0.515 · 0.218 | 0.625 · 0.385 |
| **six-head CNN, SGD, MGDA** | 0.559 [0.538, 0.581] | 0.400 [0.380, 0.428] | 0.616 [0.593, 0.638] | 0.412 · 0.354 | 0.664 · 0.614 | 0.500 · 0.476 | 0.523 · 0.212 | 0.631 · 0.424 |
| **six-head CNN, SGD, MGDA-GN** | 0.632 [0.618, 0.646] | 0.516 [0.499, 0.535] | 0.702 [0.690, 0.713] | 0.672 · 0.600 | 0.693 · 0.640 | 0.517 · 0.554 | 0.526 · 0.267 | 0.699 · 0.428 |
| **six-head CNN, SGD, MGDA-LN** | 0.648 [0.629, 0.667] | 0.520 [0.501, 0.547] | 0.700 [0.688, 0.714] | 0.668 · 0.576 | 0.695 · 0.631 | 0.590 · 0.634 | 0.497 · 0.288 | 0.700 · 0.404 |
| **six-head CNN, SGD, MGDA-LGN** | 0.651 [0.631, 0.670] | 0.485 [0.460, 0.520] | 0.681 [0.665, 0.696] | 0.635 · 0.519 | 0.701 · 0.624 | 0.601 · 0.511 | 0.519 · 0.226 | 0.675 · 0.421 |
| **six-head CNN, SGD, SVD-PGA** | 0.612 [0.601, 0.622] | 0.500 [0.477, 0.525] | 0.679 [0.668, 0.691] | 0.646 · 0.583 | 0.701 · 0.643 | 0.500 · 0.486 | 0.547 · 0.223 | 0.702 · 0.434 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.592 [0.577, 0.606] | 0.474 [0.456, 0.494] | 0.644 [0.630, 0.657] | 0.591 · 0.574 | 0.701 · 0.615 | 0.500 · 0.461 | 0.546 · 0.225 | 0.635 · 0.395 |
| **six-head CNN, SGD, UPGrad** | 0.605 [0.592, 0.618] | 0.496 [0.477, 0.517] | 0.673 [0.659, 0.685] | 0.524 · 0.596 | 0.695 · 0.610 | 0.528 · 0.416 | 0.562 · 0.247 | 0.688 · 0.435 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.601 · 0.512 | 0.422 · 0.540 | 0.461 · 0.102 |
| **six-head CNN, SGD, MGDA** | 0.543 · 0.472 | 0.409 · 0.467 | 0.480 · 0.137 |
| **six-head CNN, SGD, MGDA-GN** | 0.510 · 0.499 | 0.462 · 0.561 | 0.555 · 0.165 |
| **six-head CNN, SGD, MGDA-LN** | 0.497 · 0.512 | 0.564 · 0.567 | 0.551 · 0.208 |
| **six-head CNN, SGD, MGDA-LGN** | 0.589 · 0.511 | 0.453 · 0.511 | 0.501 · 0.115 |
| **six-head CNN, SGD, SVD-PGA** | 0.508 · 0.481 | 0.427 · 0.566 | 0.550 · 0.145 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.504 · 0.449 | 0.427 · 0.558 | 0.546 · 0.120 |
| **six-head CNN, SGD, UPGrad** | 0.498 · 0.503 | 0.462 · 0.557 | 0.514 · 0.111 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.676 [0.665, 0.686] | 0.486 [0.464, 0.513] | 0.765 [0.755, 0.774] | 0.734 · 0.582 | 0.791 · 0.587 | 0.500 · 0.575 | 0.562 · 0.208 | 0.742 · 0.385 |
| **six-head CNN, SGD, MGDA** | 0.579 [0.556, 0.601] | 0.312 [0.297, 0.335] | 0.631 [0.608, 0.655] | 0.446 · 0.255 | 0.693 · 0.593 | 0.500 · 0.472 | 0.510 · 0.131 | 0.695 · 0.400 |
| **six-head CNN, SGD, MGDA-GN** | 0.709 [0.696, 0.721] | 0.509 [0.492, 0.528] | 0.786 [0.776, 0.794] | 0.761 · 0.592 | 0.783 · 0.637 | 0.567 · 0.551 | 0.596 · 0.252 | 0.788 · 0.428 |
| **six-head CNN, SGD, MGDA-LN** | 0.705 [0.686, 0.723] | 0.507 [0.487, 0.534] | 0.774 [0.764, 0.786] | 0.753 · 0.565 | 0.767 · 0.621 | 0.603 · 0.596 | 0.544 · 0.287 | 0.775 · 0.382 |
| **six-head CNN, SGD, MGDA-LGN** | 0.707 [0.687, 0.726] | 0.442 [0.415, 0.476] | 0.740 [0.725, 0.755] | 0.724 · 0.503 | 0.739 · 0.517 | 0.652 · 0.501 | 0.565 · 0.220 | 0.744 · 0.412 |
| **six-head CNN, SGD, SVD-PGA** | 0.688 [0.679, 0.697] | 0.489 [0.467, 0.516] | 0.760 [0.751, 0.770] | 0.757 · 0.577 | 0.791 · 0.636 | 0.500 · 0.483 | 0.640 · 0.210 | 0.786 · 0.429 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.669 [0.655, 0.681] | 0.450 [0.432, 0.471] | 0.715 [0.702, 0.726] | 0.702 · 0.554 | 0.787 · 0.603 | 0.500 · 0.456 | 0.636 · 0.214 | 0.730 · 0.388 |
| **six-head CNN, SGD, UPGrad** | 0.651 [0.637, 0.664] | 0.373 [0.356, 0.394] | 0.691 [0.677, 0.705] | 0.685 · 0.592 | 0.699 · 0.468 | 0.574 · 0.414 | 0.648 · 0.231 | 0.632 · 0.236 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.601 · 0.512 | 0.498 · 0.004 | 0.422 · 0.540 | 0.461 · 0.102 |
| **six-head CNN, SGD, MGDA** | 0.543 · 0.472 | 0.365 · 0.005 | 0.409 · 0.467 | 0.480 · 0.137 |
| **six-head CNN, SGD, MGDA-GN** | 0.510 · 0.499 | 0.488 · 0.005 | 0.462 · 0.561 | 0.555 · 0.165 |
| **six-head CNN, SGD, MGDA-LN** | 0.497 · 0.512 | 0.486 · 0.015 | 0.564 · 0.567 | 0.551 · 0.208 |
| **six-head CNN, SGD, MGDA-LGN** | 0.589 · 0.511 | 0.456 · 0.005 | 0.453 · 0.511 | 0.501 · 0.115 |
| **six-head CNN, SGD, SVD-PGA** | 0.508 · 0.481 | 0.494 · 0.004 | 0.427 · 0.566 | 0.550 · 0.145 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.504 · 0.449 | 0.482 · 0.004 | 0.427 · 0.558 | 0.546 · 0.120 |
| **six-head CNN, SGD, UPGrad** | 0.498 · 0.503 | 0.361 · 0.004 | 0.462 · 0.557 | 0.514 · 0.111 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.691 [0.676, 0.704] | 0.840 [0.830, 0.849] | 0.750 [0.738, 0.761] | 0.632 · 0.838 | 0.672 · 0.863 | 0.762 · 0.903 | 0.673 · 0.777 | 0.719 · 0.851 |
| **six-head CNN, SGD, MGDA** | 0.679 [0.662, 0.696] | 0.843 [0.835, 0.852] | 0.750 [0.736, 0.762] | 0.589 · 0.886 | 0.668 · 0.833 | 0.744 · 0.917 | 0.650 · 0.760 | 0.682 · 0.858 |
| **six-head CNN, SGD, MGDA-GN** | 0.672 [0.659, 0.685] | 0.834 [0.825, 0.845] | 0.727 [0.717, 0.738] | 0.612 · 0.837 | 0.684 · 0.855 | 0.690 · 0.863 | 0.644 · 0.790 | 0.717 · 0.866 |
| **six-head CNN, SGD, MGDA-LN** | 0.680 [0.666, 0.694] | 0.828 [0.820, 0.839] | 0.743 [0.731, 0.755] | 0.677 · 0.810 | 0.690 · 0.853 | 0.706 · 0.914 | 0.631 · 0.773 | 0.719 · 0.862 |
| **six-head CNN, SGD, MGDA-LGN** | 0.684 [0.668, 0.701] | 0.837 [0.824, 0.849] | 0.751 [0.737, 0.766] | 0.585 · 0.853 | 0.679 · 0.859 | 0.701 · 0.882 | 0.662 · 0.788 | 0.718 · 0.863 |
| **six-head CNN, SGD, SVD-PGA** | 0.667 [0.650, 0.684] | 0.836 [0.828, 0.843] | 0.739 [0.728, 0.750] | 0.623 · 0.780 | 0.685 · 0.855 | 0.682 · 0.887 | 0.667 · 0.807 | 0.668 · 0.877 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.672 [0.657, 0.687] | 0.833 [0.822, 0.846] | 0.738 [0.725, 0.751] | 0.601 · 0.838 | 0.684 · 0.863 | 0.714 · 0.887 | 0.677 · 0.782 | 0.685 · 0.862 |
| **six-head CNN, SGD, UPGrad** | 0.684 [0.668, 0.700] | 0.852 [0.845, 0.859] | 0.750 [0.739, 0.760] | 0.648 · 0.869 | 0.688 · 0.881 | 0.738 · 0.895 | 0.669 · 0.785 | 0.700 · 0.884 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.491 · 0.568 | 0.527 · 0.958 | 0.514 · 0.444 | 0.508 · 0.689 |
| **six-head CNN, SGD, MGDA** | 0.535 · 0.608 | 0.537 · 0.950 | 0.544 · 0.438 | 0.509 · 0.736 |
| **six-head CNN, SGD, MGDA-GN** | 0.496 · 0.532 | 0.498 · 0.953 | 0.542 · 0.416 | 0.437 · 0.671 |
| **six-head CNN, SGD, MGDA-LN** | 0.499 · 0.542 | 0.547 · 0.945 | 0.516 · 0.409 | 0.465 · 0.660 |
| **six-head CNN, SGD, MGDA-LGN** | 0.493 · 0.528 | 0.535 · 0.948 | 0.580 · 0.441 | 0.537 · 0.705 |
| **six-head CNN, SGD, SVD-PGA** | 0.529 · 0.576 | 0.545 · 0.956 | 0.505 · 0.402 | 0.456 · 0.703 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.468 · 0.516 | 0.490 · 0.947 | 0.556 · 0.454 | 0.488 · 0.695 |
| **six-head CNN, SGD, UPGrad** | 0.474 · 0.523 | 0.494 · 0.967 | 0.511 · 0.350 | 0.511 · 0.712 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.591 [0.575, 0.606] | 0.647 [0.629, 0.671] | 0.648 [0.634, 0.662] | 0.545 · 0.688 | 0.578 · 0.689 | 0.676 · 0.748 | 0.539 · 0.513 | 0.623 · 0.626 |
| **six-head CNN, SGD, MGDA** | 0.617 [0.598, 0.636] | 0.666 [0.645, 0.689] | 0.648 [0.631, 0.667] | 0.571 · 0.776 | 0.596 · 0.646 | 0.711 · 0.801 | 0.527 · 0.528 | 0.588 · 0.565 |
| **six-head CNN, SGD, MGDA-GN** | 0.559 [0.543, 0.575] | 0.609 [0.590, 0.633] | 0.592 [0.576, 0.609] | 0.541 · 0.690 | 0.578 · 0.615 | 0.530 · 0.667 | 0.513 · 0.527 | 0.614 · 0.561 |
| **six-head CNN, SGD, MGDA-LN** | 0.585 [0.568, 0.602] | 0.626 [0.607, 0.651] | 0.633 [0.618, 0.648] | 0.605 · 0.711 | 0.585 · 0.678 | 0.572 · 0.772 | 0.568 · 0.540 | 0.623 · 0.599 |
| **six-head CNN, SGD, MGDA-LGN** | 0.615 [0.594, 0.635] | 0.638 [0.616, 0.668] | 0.647 [0.628, 0.667] | 0.571 · 0.682 | 0.584 · 0.664 | 0.661 · 0.751 | 0.524 · 0.560 | 0.624 · 0.593 |
| **six-head CNN, SGD, SVD-PGA** | 0.578 [0.559, 0.598] | 0.637 [0.619, 0.656] | 0.625 [0.610, 0.641] | 0.586 · 0.710 | 0.606 · 0.624 | 0.518 · 0.725 | 0.555 · 0.587 | 0.611 · 0.616 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.579 [0.562, 0.598] | 0.629 [0.607, 0.655] | 0.620 [0.601, 0.640] | 0.538 · 0.691 | 0.584 · 0.622 | 0.578 · 0.730 | 0.582 · 0.576 | 0.619 · 0.642 |
| **six-head CNN, SGD, UPGrad** | 0.581 [0.562, 0.601] | 0.641 [0.621, 0.664] | 0.628 [0.611, 0.644] | 0.549 · 0.713 | 0.584 · 0.687 | 0.640 · 0.702 | 0.530 · 0.563 | 0.640 · 0.623 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.491 · 0.568 | 0.514 · 0.444 | 0.508 · 0.689 |
| **six-head CNN, SGD, MGDA** | 0.535 · 0.608 | 0.544 · 0.438 | 0.509 · 0.736 |
| **six-head CNN, SGD, MGDA-GN** | 0.496 · 0.532 | 0.542 · 0.416 | 0.437 · 0.671 |
| **six-head CNN, SGD, MGDA-LN** | 0.499 · 0.542 | 0.516 · 0.409 | 0.465 · 0.660 |
| **six-head CNN, SGD, MGDA-LGN** | 0.493 · 0.528 | 0.580 · 0.441 | 0.537 · 0.705 |
| **six-head CNN, SGD, SVD-PGA** | 0.529 · 0.576 | 0.505 · 0.402 | 0.456 · 0.703 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.468 · 0.516 | 0.556 · 0.454 | 0.488 · 0.695 |
| **six-head CNN, SGD, UPGrad** | 0.474 · 0.523 | 0.511 · 0.350 | 0.511 · 0.712 |
