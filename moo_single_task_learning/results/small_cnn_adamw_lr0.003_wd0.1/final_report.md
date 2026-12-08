# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.876 [0.860, 0.890] | 0.887 [0.871, 0.904] | 0.947 [0.940, 0.954] | 0.660 · 0.645 | 0.960 · 0.992 | 0.980 · 0.997 | 0.860 · 0.924 | 0.920 · 0.985 |
| **six-head CNN, AdamW, MGDA** | 0.836 [0.820, 0.851] | 0.904 [0.888, 0.918] | 0.956 [0.949, 0.963] | 0.665 · 0.702 | 0.930 · 0.981 | 0.960 · 0.992 | 0.790 · 0.934 | 0.835 · 0.877 |
| **six-head CNN, AdamW, MGDA-GN** | 0.771 [0.752, 0.790] | 0.908 [0.892, 0.922] | 0.958 [0.949, 0.965] | 0.400 · 0.666 | 0.825 · 0.956 | 0.945 · 0.988 | 0.930 · 0.972 | 0.760 · 0.940 |
| **six-head CNN, AdamW, MGDA-LN** | 0.760 [0.741, 0.778] | 0.863 [0.848, 0.876] | 0.929 [0.921, 0.937] | 0.600 · 0.579 | 0.900 · 0.961 | 0.949 · 0.993 | 0.650 · 0.878 | 0.700 · 0.942 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.799 [0.783, 0.813] | 0.882 [0.869, 0.895] | 0.941 [0.934, 0.947] | 0.455 · 0.622 | 0.875 · 0.978 | 0.985 · 0.997 | 0.805 · 0.945 | 0.875 · 0.960 |
| **six-head CNN, AdamW, SVD-PGA** | 0.670 [0.657, 0.683] | 0.813 [0.796, 0.830] | 0.904 [0.893, 0.913] | 0.255 · 0.511 | 0.900 · 0.959 | 0.940 · 0.974 | 0.745 · 0.966 | 0.515 · 0.730 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.840 [0.824, 0.856] | 0.893 [0.880, 0.907] | 0.943 [0.934, 0.951] | 0.675 · 0.620 | 0.820 · 0.869 | 0.955 · 0.985 | 0.970 · 0.988 | 0.780 · 0.949 |
| **six-head CNN, AdamW, UPGrad** | 0.863 [0.848, 0.878] | 0.870 [0.855, 0.886] | 0.945 [0.937, 0.953] | 0.540 · 0.620 | 0.975 · 0.992 | 0.970 · 0.996 | 0.890 · 0.941 | 0.940 · 0.989 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.598 [0.583, 0.613] | 0.473 [0.454, 0.496] | 0.642 [0.630, 0.655] | 0.557 · 0.595 | 0.684 · 0.601 | 0.509 · 0.543 | 0.529 · 0.245 | 0.684 · 0.414 |
| **six-head CNN, AdamW, MGDA** | 0.625 [0.613, 0.636] | 0.469 [0.448, 0.496] | 0.654 [0.641, 0.666] | 0.669 · 0.537 | 0.686 · 0.617 | 0.500 · 0.448 | 0.515 · 0.228 | 0.699 · 0.406 |
| **six-head CNN, AdamW, MGDA-GN** | 0.596 [0.584, 0.609] | 0.458 [0.436, 0.488] | 0.621 [0.608, 0.634] | 0.498 · 0.547 | 0.720 · 0.591 | 0.518 · 0.488 | 0.525 · 0.182 | 0.713 · 0.419 |
| **six-head CNN, AdamW, MGDA-LN** | 0.625 [0.606, 0.643] | 0.426 [0.403, 0.456] | 0.626 [0.608, 0.645] | 0.668 · 0.585 | 0.701 · 0.589 | 0.604 · 0.506 | 0.511 · 0.209 | 0.668 · 0.445 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.593 [0.575, 0.611] | 0.428 [0.412, 0.452] | 0.630 [0.613, 0.647] | 0.500 · 0.472 | 0.684 · 0.538 | 0.523 · 0.475 | 0.525 · 0.194 | 0.682 · 0.444 |
| **six-head CNN, AdamW, SVD-PGA** | 0.605 [0.587, 0.622] | 0.506 [0.484, 0.532] | 0.672 [0.657, 0.688] | 0.565 · 0.595 | 0.701 · 0.604 | 0.524 · 0.491 | 0.582 · 0.238 | 0.698 · 0.442 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.642 [0.624, 0.661] | 0.490 [0.461, 0.521] | 0.658 [0.638, 0.677] | 0.575 · 0.533 | 0.691 · 0.640 | 0.555 · 0.540 | 0.549 · 0.236 | 0.695 · 0.442 |
| **six-head CNN, AdamW, UPGrad** | 0.674 [0.657, 0.690] | 0.513 [0.484, 0.548] | 0.700 [0.684, 0.716] | 0.649 · 0.584 | 0.701 · 0.629 | 0.634 · 0.473 | 0.513 · 0.212 | 0.697 · 0.474 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.510 · 0.524 | 0.462 · 0.519 | 0.505 · 0.133 |
| **six-head CNN, AdamW, MGDA** | 0.505 · 0.365 | 0.530 · 0.559 | 0.493 · 0.103 |
| **six-head CNN, AdamW, MGDA-GN** | 0.511 · 0.394 | 0.435 · 0.538 | 0.519 · 0.105 |
| **six-head CNN, AdamW, MGDA-LN** | 0.534 · 0.365 | 0.433 · 0.521 | 0.488 · 0.101 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.527 · 0.434 | 0.443 · 0.463 | 0.527 · 0.113 |
| **six-head CNN, AdamW, SVD-PGA** | 0.484 · 0.454 | 0.475 · 0.573 | 0.496 · 0.124 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.596 · 0.500 | 0.507 · 0.557 | 0.517 · 0.117 |
| **six-head CNN, AdamW, UPGrad** | 0.587 · 0.510 | 0.512 · 0.558 | 0.487 · 0.110 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.655 [0.639, 0.669] | 0.451 [0.431, 0.473] | 0.713 [0.701, 0.723] | 0.684 · 0.590 | 0.743 · 0.594 | 0.509 · 0.537 | 0.609 · 0.237 | 0.712 · 0.391 |
| **six-head CNN, AdamW, MGDA** | 0.685 [0.673, 0.696] | 0.455 [0.434, 0.481] | 0.736 [0.725, 0.746] | 0.751 · 0.528 | 0.775 · 0.602 | 0.500 · 0.443 | 0.562 · 0.226 | 0.788 · 0.401 |
| **six-head CNN, AdamW, MGDA-GN** | 0.650 [0.637, 0.661] | 0.417 [0.394, 0.447] | 0.678 [0.666, 0.689] | 0.496 · 0.472 | 0.761 · 0.553 | 0.559 · 0.477 | 0.619 · 0.174 | 0.798 · 0.417 |
| **six-head CNN, AdamW, MGDA-LN** | 0.705 [0.688, 0.722] | 0.417 [0.394, 0.446] | 0.725 [0.710, 0.741] | 0.749 · 0.577 | 0.791 · 0.582 | 0.624 · 0.502 | 0.607 · 0.202 | 0.767 · 0.443 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.647 [0.631, 0.662] | 0.389 [0.374, 0.412] | 0.702 [0.688, 0.716] | 0.500 · 0.395 | 0.780 · 0.527 | 0.538 · 0.470 | 0.606 · 0.191 | 0.762 · 0.442 |
| **six-head CNN, AdamW, SVD-PGA** | 0.660 [0.646, 0.675] | 0.481 [0.459, 0.507] | 0.730 [0.714, 0.745] | 0.608 · 0.582 | 0.791 · 0.601 | 0.537 · 0.474 | 0.638 · 0.221 | 0.773 · 0.436 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.707 [0.690, 0.724] | 0.472 [0.444, 0.501] | 0.730 [0.714, 0.746] | 0.708 · 0.531 | 0.788 · 0.633 | 0.568 · 0.533 | 0.576 · 0.223 | 0.778 · 0.437 |
| **six-head CNN, AdamW, UPGrad** | 0.738 [0.721, 0.753] | 0.499 [0.470, 0.532] | 0.766 [0.752, 0.778] | 0.725 · 0.573 | 0.791 · 0.626 | 0.705 · 0.470 | 0.540 · 0.196 | 0.774 · 0.467 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.510 · 0.524 | 0.432 · 0.004 | 0.462 · 0.519 | 0.505 · 0.133 |
| **six-head CNN, AdamW, MGDA** | 0.505 · 0.365 | 0.498 · 0.005 | 0.530 · 0.559 | 0.493 · 0.103 |
| **six-head CNN, AdamW, MGDA-GN** | 0.511 · 0.394 | 0.378 · 0.004 | 0.435 · 0.538 | 0.519 · 0.105 |
| **six-head CNN, AdamW, MGDA-LN** | 0.534 · 0.365 | 0.492 · 0.004 | 0.433 · 0.521 | 0.488 · 0.101 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.527 · 0.434 | 0.400 · 0.004 | 0.443 · 0.463 | 0.527 · 0.113 |
| **six-head CNN, AdamW, SVD-PGA** | 0.484 · 0.454 | 0.486 · 0.005 | 0.475 · 0.573 | 0.496 · 0.124 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.596 · 0.500 | 0.496 · 0.004 | 0.507 · 0.557 | 0.517 · 0.117 |
| **six-head CNN, AdamW, UPGrad** | 0.587 · 0.510 | 0.478 · 0.004 | 0.512 · 0.558 | 0.487 · 0.110 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.681 [0.665, 0.697] | 0.836 [0.825, 0.847] | 0.754 [0.741, 0.766] | 0.652 · 0.845 | 0.669 · 0.868 | 0.682 · 0.894 | 0.690 · 0.777 | 0.732 · 0.877 |
| **six-head CNN, AdamW, MGDA** | 0.689 [0.675, 0.702] | 0.841 [0.832, 0.851] | 0.758 [0.747, 0.769] | 0.655 · 0.840 | 0.644 · 0.849 | 0.783 · 0.912 | 0.677 · 0.772 | 0.677 · 0.859 |
| **six-head CNN, AdamW, MGDA-GN** | 0.696 [0.680, 0.712] | 0.847 [0.837, 0.858] | 0.754 [0.740, 0.768] | 0.589 · 0.830 | 0.648 · 0.843 | 0.791 · 0.892 | 0.654 · 0.787 | 0.732 · 0.870 |
| **six-head CNN, AdamW, MGDA-LN** | 0.647 [0.633, 0.660] | 0.834 [0.823, 0.845] | 0.737 [0.726, 0.748] | 0.600 · 0.834 | 0.688 · 0.865 | 0.716 · 0.898 | 0.610 · 0.784 | 0.694 · 0.881 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.683 [0.666, 0.699] | 0.841 [0.831, 0.852] | 0.752 [0.739, 0.765] | 0.662 · 0.829 | 0.682 · 0.865 | 0.776 · 0.914 | 0.669 · 0.765 | 0.669 · 0.878 |
| **six-head CNN, AdamW, SVD-PGA** | 0.709 [0.695, 0.722] | 0.841 [0.830, 0.852] | 0.755 [0.742, 0.767] | 0.636 · 0.834 | 0.657 · 0.820 | 0.794 · 0.915 | 0.679 · 0.803 | 0.718 · 0.847 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.666 [0.649, 0.683] | 0.837 [0.828, 0.847] | 0.739 [0.728, 0.751] | 0.652 · 0.853 | 0.632 · 0.837 | 0.699 · 0.907 | 0.673 · 0.811 | 0.702 · 0.873 |
| **six-head CNN, AdamW, UPGrad** | 0.681 [0.665, 0.696] | 0.847 [0.838, 0.855] | 0.757 [0.746, 0.768] | 0.575 · 0.855 | 0.651 · 0.849 | 0.736 · 0.905 | 0.665 · 0.794 | 0.718 · 0.870 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.511 · 0.555 | 0.543 · 0.941 | 0.520 · 0.451 | 0.474 · 0.670 |
| **six-head CNN, AdamW, MGDA** | 0.514 · 0.581 | 0.539 · 0.946 | 0.525 · 0.417 | 0.561 · 0.703 |
| **six-head CNN, AdamW, MGDA-GN** | 0.549 · 0.602 | 0.518 · 0.964 | 0.535 · 0.429 | 0.545 · 0.700 |
| **six-head CNN, AdamW, MGDA-LN** | 0.453 · 0.510 | 0.492 · 0.966 | 0.519 · 0.408 | 0.420 · 0.663 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.487 · 0.539 | 0.498 · 0.951 | 0.521 · 0.405 | 0.502 · 0.666 |
| **six-head CNN, AdamW, SVD-PGA** | 0.530 · 0.596 | 0.549 · 0.953 | 0.541 · 0.435 | 0.568 · 0.720 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.462 · 0.501 | 0.496 · 0.961 | 0.505 · 0.365 | 0.467 · 0.643 |
| **six-head CNN, AdamW, UPGrad** | 0.517 · 0.563 | 0.516 · 0.968 | 0.537 · 0.483 | 0.514 · 0.682 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.573 [0.553, 0.593] | 0.636 [0.614, 0.665] | 0.646 [0.628, 0.664] | 0.558 · 0.718 | 0.599 · 0.661 | 0.523 · 0.745 | 0.558 · 0.563 | 0.657 · 0.638 |
| **six-head CNN, AdamW, MGDA** | 0.625 [0.609, 0.641] | 0.657 [0.637, 0.682] | 0.660 [0.645, 0.674] | 0.610 · 0.708 | 0.596 · 0.657 | 0.705 · 0.777 | 0.564 · 0.574 | 0.648 · 0.573 |
| **six-head CNN, AdamW, MGDA-GN** | 0.625 [0.606, 0.643] | 0.651 [0.628, 0.680] | 0.658 [0.640, 0.677] | 0.564 · 0.716 | 0.562 · 0.644 | 0.737 · 0.782 | 0.548 · 0.573 | 0.611 · 0.574 |
| **six-head CNN, AdamW, MGDA-LN** | 0.550 [0.533, 0.568] | 0.616 [0.595, 0.640] | 0.620 [0.605, 0.636] | 0.479 · 0.672 | 0.584 · 0.660 | 0.600 · 0.761 | 0.564 · 0.579 | 0.634 · 0.640 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.597 [0.577, 0.617] | 0.629 [0.605, 0.657] | 0.633 [0.613, 0.652] | 0.570 · 0.708 | 0.587 · 0.625 | 0.697 · 0.766 | 0.592 · 0.531 | 0.599 · 0.649 |
| **six-head CNN, AdamW, SVD-PGA** | 0.624 [0.608, 0.639] | 0.657 [0.636, 0.683] | 0.653 [0.635, 0.670] | 0.609 · 0.733 | 0.560 · 0.603 | 0.724 · 0.801 | 0.514 · 0.574 | 0.624 · 0.615 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.545 [0.525, 0.566] | 0.602 [0.585, 0.626] | 0.616 [0.599, 0.633] | 0.539 · 0.710 | 0.527 · 0.584 | 0.558 · 0.771 | 0.523 · 0.548 | 0.627 · 0.583 |
| **six-head CNN, AdamW, UPGrad** | 0.608 [0.591, 0.625] | 0.644 [0.628, 0.667] | 0.662 [0.647, 0.678] | 0.561 · 0.698 | 0.579 · 0.690 | 0.630 · 0.753 | 0.563 · 0.528 | 0.620 · 0.638 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.511 · 0.555 | 0.520 · 0.451 | 0.474 · 0.670 |
| **six-head CNN, AdamW, MGDA** | 0.514 · 0.581 | 0.525 · 0.417 | 0.561 · 0.703 |
| **six-head CNN, AdamW, MGDA-GN** | 0.549 · 0.602 | 0.535 · 0.429 | 0.545 · 0.700 |
| **six-head CNN, AdamW, MGDA-LN** | 0.453 · 0.510 | 0.519 · 0.408 | 0.420 · 0.663 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.487 · 0.539 | 0.521 · 0.405 | 0.502 · 0.666 |
| **six-head CNN, AdamW, SVD-PGA** | 0.530 · 0.596 | 0.541 · 0.435 | 0.568 · 0.720 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.462 · 0.501 | 0.505 · 0.365 | 0.467 · 0.643 |
| **six-head CNN, AdamW, UPGrad** | 0.517 · 0.563 | 0.537 · 0.483 | 0.514 · 0.682 |
