# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.877 [0.861, 0.892] | 0.941 [0.932, 0.949] | 0.976 [0.971, 0.980] | 0.545 · 0.628 | 0.940 · 0.991 | 0.990 · 0.999 | 0.950 · 0.992 | 0.960 · 0.999 |
| **six-head CNN, SGD, MGDA** | 0.862 [0.846, 0.877] | 0.930 [0.920, 0.940] | 0.969 [0.964, 0.974] | 0.570 · 0.622 | 0.925 · 0.987 | 0.970 · 0.994 | 0.900 · 0.958 | 0.945 · 0.990 |
| **six-head CNN, SGD, MGDA-GN** | 0.887 [0.871, 0.901] | 0.952 [0.944, 0.960] | 0.977 [0.972, 0.981] | 0.625 · 0.666 | 0.905 · 0.981 | 0.995 · 0.999 | 0.935 · 0.969 | 0.975 · 0.998 |
| **six-head CNN, SGD, MGDA-LN** | 0.882 [0.865, 0.898] | 0.942 [0.927, 0.955] | 0.976 [0.970, 0.981] | 0.675 · 0.688 | 0.930 · 0.988 | 0.970 · 0.988 | 0.915 · 0.969 | 0.920 · 0.998 |
| **six-head CNN, SGD, MGDA-LGN** | 0.870 [0.854, 0.885] | 0.949 [0.941, 0.956] | 0.978 [0.974, 0.981] | 0.605 · 0.649 | 0.905 · 0.989 | 0.995 · 1.000 | 0.925 · 0.977 | 0.920 · 1.000 |
| **six-head CNN, SGD, SVD-PGA** | 0.874 [0.858, 0.890] | 0.924 [0.911, 0.936] | 0.967 [0.960, 0.972] | 0.640 · 0.673 | 0.930 · 0.994 | 0.990 · 0.999 | 0.935 · 0.962 | 0.875 · 0.976 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.863 [0.845, 0.879] | 0.922 [0.909, 0.934] | 0.964 [0.958, 0.970] | 0.625 · 0.665 | 0.915 · 0.989 | 0.990 · 1.000 | 0.925 · 0.967 | 0.860 · 0.981 |
| **six-head CNN, SGD, UPGrad** | 0.899 [0.887, 0.911] | 0.963 [0.958, 0.967] | 0.983 [0.981, 0.985] | 0.600 · 0.624 | 0.965 · 1.000 | 0.990 · 0.999 | 0.990 · 0.993 | 0.950 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.643 [0.624, 0.661] | 0.524 [0.500, 0.553] | 0.706 [0.690, 0.721] | 0.676 · 0.603 | 0.709 · 0.630 | 0.586 · 0.514 | 0.516 · 0.308 | 0.674 · 0.442 |
| **six-head CNN, SGD, MGDA** | 0.564 [0.541, 0.587] | 0.367 [0.351, 0.390] | 0.585 [0.566, 0.603] | 0.440 · 0.353 | 0.687 · 0.567 | 0.546 · 0.480 | 0.530 · 0.231 | 0.593 · 0.456 |
| **six-head CNN, SGD, MGDA-GN** | 0.635 [0.615, 0.654] | 0.403 [0.380, 0.436] | 0.619 [0.598, 0.641] | 0.563 · 0.469 | 0.678 · 0.589 | 0.663 · 0.501 | 0.523 · 0.278 | 0.686 · 0.450 |
| **six-head CNN, SGD, MGDA-LN** | 0.623 [0.601, 0.645] | 0.490 [0.469, 0.521] | 0.672 [0.655, 0.687] | 0.496 · 0.504 | 0.701 · 0.575 | 0.643 · 0.551 | 0.537 · 0.186 | 0.713 · 0.476 |
| **six-head CNN, SGD, MGDA-LGN** | 0.656 [0.633, 0.677] | 0.450 [0.425, 0.488] | 0.669 [0.648, 0.690] | 0.678 · 0.517 | 0.675 · 0.615 | 0.706 · 0.533 | 0.503 · 0.290 | 0.711 · 0.491 |
| **six-head CNN, SGD, SVD-PGA** | 0.612 [0.588, 0.635] | 0.370 [0.353, 0.398] | 0.589 [0.569, 0.609] | 0.502 · 0.378 | 0.658 · 0.580 | 0.693 · 0.494 | 0.503 · 0.285 | 0.677 · 0.411 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.580 [0.561, 0.599] | 0.390 [0.369, 0.422] | 0.602 [0.581, 0.623] | 0.469 · 0.424 | 0.569 · 0.576 | 0.652 · 0.503 | 0.503 · 0.278 | 0.711 · 0.457 |
| **six-head CNN, SGD, UPGrad** | 0.633 [0.615, 0.651] | 0.493 [0.470, 0.520] | 0.674 [0.661, 0.686] | 0.674 · 0.579 | 0.709 · 0.634 | 0.538 · 0.483 | 0.544 · 0.219 | 0.704 · 0.379 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.514 · 0.549 | 0.491 · 0.567 | 0.498 · 0.123 |
| **six-head CNN, SGD, MGDA** | 0.499 · 0.410 | 0.422 · 0.412 | 0.526 · 0.107 |
| **six-head CNN, SGD, MGDA-GN** | 0.500 · 0.365 | 0.495 · 0.446 | 0.523 · 0.177 |
| **six-head CNN, SGD, MGDA-LN** | 0.503 · 0.448 | 0.497 · 0.554 | 0.542 · 0.128 |
| **six-head CNN, SGD, MGDA-LGN** | 0.496 · 0.420 | 0.512 · 0.474 | 0.568 · 0.159 |
| **six-head CNN, SGD, SVD-PGA** | 0.496 · 0.333 | 0.489 · 0.459 | 0.520 · 0.141 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.503 · 0.360 | 0.427 · 0.449 | 0.543 · 0.118 |
| **six-head CNN, SGD, UPGrad** | 0.488 · 0.402 | 0.472 · 0.565 | 0.527 · 0.130 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.713 [0.696, 0.731] | 0.514 [0.490, 0.544] | 0.780 [0.768, 0.792] | 0.764 · 0.599 | 0.799 · 0.622 | 0.615 · 0.508 | 0.584 · 0.302 | 0.754 · 0.437 |
| **six-head CNN, SGD, MGDA** | 0.622 [0.600, 0.645] | 0.322 [0.310, 0.343] | 0.663 [0.649, 0.678] | 0.449 · 0.252 | 0.771 · 0.552 | 0.601 · 0.476 | 0.615 · 0.219 | 0.651 · 0.454 |
| **six-head CNN, SGD, MGDA-GN** | 0.720 [0.701, 0.738] | 0.391 [0.368, 0.423] | 0.717 [0.701, 0.733] | 0.681 · 0.454 | 0.760 · 0.571 | 0.730 · 0.492 | 0.600 · 0.266 | 0.772 · 0.446 |
| **six-head CNN, SGD, MGDA-LN** | 0.703 [0.682, 0.723] | 0.480 [0.458, 0.512] | 0.760 [0.747, 0.772] | 0.629 · 0.496 | 0.784 · 0.562 | 0.673 · 0.546 | 0.615 · 0.181 | 0.798 · 0.471 |
| **six-head CNN, SGD, MGDA-LGN** | 0.728 [0.705, 0.749] | 0.438 [0.412, 0.474] | 0.749 [0.732, 0.765] | 0.738 · 0.497 | 0.739 · 0.595 | 0.776 · 0.524 | 0.576 · 0.276 | 0.793 · 0.487 |
| **six-head CNN, SGD, SVD-PGA** | 0.690 [0.667, 0.712] | 0.352 [0.335, 0.380] | 0.690 [0.674, 0.706] | 0.596 · 0.336 | 0.719 · 0.550 | 0.762 · 0.486 | 0.585 · 0.272 | 0.759 · 0.407 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.639 [0.621, 0.658] | 0.352 [0.332, 0.381] | 0.677 [0.662, 0.693] | 0.476 · 0.293 | 0.615 · 0.555 | 0.723 · 0.494 | 0.585 · 0.265 | 0.793 · 0.453 |
| **six-head CNN, SGD, UPGrad** | 0.713 [0.697, 0.730] | 0.484 [0.462, 0.511] | 0.760 [0.751, 0.770] | 0.769 · 0.575 | 0.799 · 0.620 | 0.575 · 0.476 | 0.630 · 0.205 | 0.791 · 0.378 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.514 · 0.549 | 0.494 · 0.004 | 0.491 · 0.567 | 0.498 · 0.123 |
| **six-head CNN, SGD, MGDA** | 0.499 · 0.410 | 0.428 · 0.006 | 0.422 · 0.412 | 0.526 · 0.107 |
| **six-head CNN, SGD, MGDA-GN** | 0.500 · 0.365 | 0.486 · 0.006 | 0.495 · 0.446 | 0.523 · 0.177 |
| **six-head CNN, SGD, MGDA-LN** | 0.503 · 0.448 | 0.492 · 0.008 | 0.497 · 0.554 | 0.542 · 0.128 |
| **six-head CNN, SGD, MGDA-LGN** | 0.496 · 0.420 | 0.484 · 0.005 | 0.512 · 0.474 | 0.568 · 0.159 |
| **six-head CNN, SGD, SVD-PGA** | 0.496 · 0.333 | 0.472 · 0.005 | 0.489 · 0.459 | 0.520 · 0.141 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.503 · 0.360 | 0.410 · 0.005 | 0.427 · 0.449 | 0.543 · 0.118 |
| **six-head CNN, SGD, UPGrad** | 0.488 · 0.402 | 0.498 · 0.004 | 0.472 · 0.565 | 0.527 · 0.130 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.695 [0.685, 0.703] | 0.849 [0.841, 0.858] | 0.753 [0.742, 0.762] | 0.667 · 0.816 | 0.676 · 0.853 | 0.752 · 0.910 | 0.667 · 0.801 | 0.725 · 0.866 |
| **six-head CNN, SGD, MGDA** | 0.681 [0.666, 0.696] | 0.842 [0.834, 0.850] | 0.747 [0.735, 0.758] | 0.638 · 0.853 | 0.668 · 0.854 | 0.710 · 0.886 | 0.669 · 0.798 | 0.746 · 0.885 |
| **six-head CNN, SGD, MGDA-GN** | 0.684 [0.675, 0.694] | 0.843 [0.837, 0.849] | 0.754 [0.745, 0.763] | 0.614 · 0.866 | 0.679 · 0.858 | 0.772 · 0.909 | 0.658 · 0.800 | 0.747 · 0.884 |
| **six-head CNN, SGD, MGDA-LN** | 0.683 [0.666, 0.699] | 0.830 [0.815, 0.845] | 0.748 [0.733, 0.763] | 0.650 · 0.811 | 0.664 · 0.844 | 0.718 · 0.899 | 0.646 · 0.760 | 0.731 · 0.889 |
| **six-head CNN, SGD, MGDA-LGN** | 0.699 [0.688, 0.710] | 0.852 [0.844, 0.861] | 0.764 [0.754, 0.775] | 0.671 · 0.813 | 0.680 · 0.867 | 0.723 · 0.902 | 0.677 · 0.799 | 0.743 · 0.880 |
| **six-head CNN, SGD, SVD-PGA** | 0.677 [0.664, 0.688] | 0.842 [0.836, 0.848] | 0.752 [0.743, 0.761] | 0.628 · 0.858 | 0.680 · 0.863 | 0.769 · 0.908 | 0.662 · 0.792 | 0.693 · 0.885 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.669 [0.655, 0.682] | 0.839 [0.833, 0.846] | 0.749 [0.740, 0.758] | 0.607 · 0.865 | 0.635 · 0.847 | 0.772 · 0.907 | 0.669 · 0.797 | 0.717 · 0.882 |
| **six-head CNN, SGD, UPGrad** | 0.683 [0.670, 0.695] | 0.841 [0.830, 0.851] | 0.755 [0.745, 0.764] | 0.666 · 0.822 | 0.684 · 0.867 | 0.711 · 0.889 | 0.669 · 0.789 | 0.711 · 0.867 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.484 · 0.514 | 0.545 · 0.976 | 0.514 · 0.419 | 0.488 · 0.679 |
| **six-head CNN, SGD, MGDA** | 0.494 · 0.571 | 0.582 · 0.966 | 0.508 · 0.396 | 0.475 · 0.678 |
| **six-head CNN, SGD, MGDA-GN** | 0.502 · 0.552 | 0.578 · 0.962 | 0.506 · 0.444 | 0.470 · 0.675 |
| **six-head CNN, SGD, MGDA-LN** | 0.492 · 0.545 | 0.531 · 0.956 | 0.529 · 0.426 | 0.519 · 0.705 |
| **six-head CNN, SGD, MGDA-LGN** | 0.499 · 0.542 | 0.498 · 0.965 | 0.536 · 0.447 | 0.485 · 0.710 |
| **six-head CNN, SGD, SVD-PGA** | 0.473 · 0.555 | 0.535 · 0.962 | 0.511 · 0.441 | 0.467 · 0.686 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.477 · 0.541 | 0.520 · 0.964 | 0.503 · 0.453 | 0.479 · 0.656 |
| **six-head CNN, SGD, UPGrad** | 0.489 · 0.545 | 0.496 · 0.962 | 0.519 · 0.427 | 0.474 · 0.709 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.601 [0.591, 0.612] | 0.639 [0.624, 0.659] | 0.642 [0.629, 0.656] | 0.587 · 0.702 | 0.571 · 0.619 | 0.674 · 0.773 | 0.562 · 0.534 | 0.629 · 0.570 |
| **six-head CNN, SGD, MGDA** | 0.576 [0.558, 0.593] | 0.640 [0.622, 0.663] | 0.644 [0.629, 0.659] | 0.546 · 0.721 | 0.578 · 0.662 | 0.591 · 0.725 | 0.554 · 0.550 | 0.644 · 0.654 |
| **six-head CNN, SGD, MGDA-GN** | 0.584 [0.573, 0.594] | 0.642 [0.624, 0.664] | 0.652 [0.639, 0.665] | 0.519 · 0.713 | 0.571 · 0.660 | 0.691 · 0.792 | 0.549 · 0.571 | 0.654 · 0.636 |
| **six-head CNN, SGD, MGDA-LN** | 0.590 [0.571, 0.610] | 0.643 [0.620, 0.672] | 0.652 [0.632, 0.672] | 0.577 · 0.718 | 0.584 · 0.666 | 0.609 · 0.743 | 0.541 · 0.523 | 0.635 · 0.680 |
| **six-head CNN, SGD, MGDA-LGN** | 0.597 [0.583, 0.610] | 0.656 [0.638, 0.678] | 0.654 [0.639, 0.669] | 0.595 · 0.728 | 0.578 · 0.648 | 0.596 · 0.753 | 0.568 · 0.574 | 0.647 · 0.637 |
| **six-head CNN, SGD, SVD-PGA** | 0.579 [0.564, 0.592] | 0.645 [0.629, 0.665] | 0.650 [0.637, 0.663] | 0.528 · 0.723 | 0.578 · 0.650 | 0.690 · 0.793 | 0.555 · 0.594 | 0.612 · 0.649 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.578 [0.562, 0.594] | 0.630 [0.615, 0.650] | 0.647 [0.634, 0.659] | 0.514 · 0.711 | 0.566 · 0.617 | 0.691 · 0.789 | 0.562 · 0.560 | 0.636 · 0.636 |
| **six-head CNN, SGD, UPGrad** | 0.586 [0.572, 0.601] | 0.650 [0.634, 0.671] | 0.648 [0.634, 0.662] | 0.589 · 0.708 | 0.578 · 0.679 | 0.577 · 0.717 | 0.562 · 0.573 | 0.671 · 0.659 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.484 · 0.514 | 0.514 · 0.419 | 0.488 · 0.679 |
| **six-head CNN, SGD, MGDA** | 0.494 · 0.571 | 0.508 · 0.396 | 0.475 · 0.678 |
| **six-head CNN, SGD, MGDA-GN** | 0.502 · 0.552 | 0.506 · 0.444 | 0.470 · 0.675 |
| **six-head CNN, SGD, MGDA-LN** | 0.492 · 0.545 | 0.529 · 0.426 | 0.519 · 0.705 |
| **six-head CNN, SGD, MGDA-LGN** | 0.499 · 0.542 | 0.536 · 0.447 | 0.485 · 0.710 |
| **six-head CNN, SGD, SVD-PGA** | 0.473 · 0.555 | 0.511 · 0.441 | 0.467 · 0.686 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.477 · 0.541 | 0.503 · 0.453 | 0.479 · 0.656 |
| **six-head CNN, SGD, UPGrad** | 0.489 · 0.545 | 0.519 · 0.427 | 0.474 · 0.709 |
