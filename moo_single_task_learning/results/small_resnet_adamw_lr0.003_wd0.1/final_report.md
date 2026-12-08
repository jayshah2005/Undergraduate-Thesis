# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_lr0.003_wd0.1`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, UPGrad: seed 0 on folds 2, 4, 5; seeds 0–4 on folds 1, 3

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.851 [0.836, 0.866] | 0.921 [0.911, 0.933] | 0.963 [0.958, 0.969] | 0.590 · 0.735 | 0.975 · 0.996 | 0.995 · 1.000 | 0.885 · 0.933 | 0.810 · 0.885 |
| **six-head small ResNet, AdamW, MGDA** | 0.838 [0.821, 0.854] | 0.910 [0.898, 0.921] | 0.951 [0.945, 0.957] | 0.600 · 0.666 | 0.800 · 0.915 | 0.960 · 0.996 | 0.905 · 0.905 | 0.925 · 0.996 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.842 [0.826, 0.857] | 0.876 [0.862, 0.889] | 0.921 [0.913, 0.928] | 0.665 · 0.669 | 0.930 · 0.964 | 0.980 · 0.998 | 0.935 · 0.977 | 0.700 · 0.897 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.783 [0.763, 0.801] | 0.843 [0.826, 0.861] | 0.928 [0.920, 0.935] | 0.675 · 0.600 | 0.940 · 0.984 | 0.969 · 0.983 | 0.805 · 0.872 | 0.525 · 0.859 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.893 [0.875, 0.910] | 0.922 [0.905, 0.942] | 0.973 [0.965, 0.980] | 0.760 · 0.810 | 0.970 · 0.985 | 0.959 · 0.987 | 0.955 · 0.973 | 0.820 · 0.947 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.766 [0.751, 0.781] | 0.821 [0.806, 0.836] | 0.909 [0.900, 0.917] | 0.260 · 0.438 | 0.950 · 0.928 | 0.965 · 0.993 | 0.805 · 0.972 | 0.855 · 0.977 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.772 [0.758, 0.785] | 0.892 [0.880, 0.904] | 0.945 [0.939, 0.951] | 0.425 · 0.510 | 0.975 · 0.995 | 0.955 · 0.981 | 0.970 · 0.988 | 0.535 · 0.754 |
| **six-head small ResNet, AdamW, UPGrad** | 0.870 [0.857, 0.883] | 0.948 [0.940, 0.956] | 0.976 [0.971, 0.980] | 0.585 · 0.684 | 0.985 · 0.997 | 0.985 · 1.000 | 0.960 · 0.971 | 0.835 · 0.970 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.604 [0.587, 0.621] | 0.459 [0.438, 0.488] | 0.649 [0.635, 0.664] | 0.605 · 0.492 | 0.693 · 0.652 | 0.525 · 0.535 | 0.537 · 0.247 | 0.680 · 0.424 |
| **six-head small ResNet, AdamW, MGDA** | 0.601 [0.583, 0.619] | 0.435 [0.412, 0.471] | 0.634 [0.614, 0.656] | 0.527 · 0.423 | 0.701 · 0.616 | 0.554 · 0.527 | 0.574 · 0.216 | 0.592 · 0.418 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.610 [0.590, 0.629] | 0.502 [0.480, 0.532] | 0.666 [0.648, 0.683] | 0.672 · 0.585 | 0.699 · 0.591 | 0.514 · 0.437 | 0.530 · 0.279 | 0.616 · 0.388 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.602 [0.585, 0.619] | 0.490 [0.467, 0.515] | 0.654 [0.640, 0.669] | 0.636 · 0.581 | 0.682 · 0.655 | 0.500 · 0.479 | 0.530 · 0.279 | 0.661 · 0.475 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.593 [0.575, 0.611] | 0.453 [0.431, 0.483] | 0.615 [0.598, 0.633] | 0.515 · 0.509 | 0.672 · 0.632 | 0.551 · 0.528 | 0.524 · 0.220 | 0.685 · 0.357 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.636 [0.616, 0.657] | 0.494 [0.470, 0.522] | 0.671 [0.654, 0.687] | 0.537 · 0.535 | 0.701 · 0.612 | 0.604 · 0.553 | 0.575 · 0.286 | 0.684 · 0.444 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.603 [0.587, 0.619] | 0.465 [0.443, 0.494] | 0.658 [0.640, 0.676] | 0.613 · 0.521 | 0.658 · 0.515 | 0.500 · 0.528 | 0.518 · 0.215 | 0.695 · 0.431 |
| **six-head small ResNet, AdamW, UPGrad** | 0.642 [0.627, 0.656] | 0.494 [0.474, 0.522] | 0.672 [0.660, 0.685] | 0.623 · 0.537 | 0.701 · 0.645 | 0.498 · 0.530 | 0.571 · 0.372 | 0.689 · 0.441 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.524 · 0.499 | 0.431 · 0.495 | 0.494 · 0.090 |
| **six-head small ResNet, AdamW, MGDA** | 0.498 · 0.372 | 0.476 · 0.491 | 0.533 · 0.118 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.520 · 0.473 | 0.437 · 0.553 | 0.496 · 0.114 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.527 · 0.456 | 0.427 · 0.575 | 0.492 · 0.124 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.498 · 0.398 | 0.445 · 0.535 | 0.543 · 0.119 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.579 · 0.461 | 0.488 · 0.549 | 0.486 · 0.111 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.539 · 0.477 | 0.431 · 0.520 | 0.492 · 0.115 |
| **six-head small ResNet, AdamW, UPGrad** | 0.577 · 0.478 | 0.539 · 0.544 | 0.520 · 0.113 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.630 [0.614, 0.645] | 0.416 [0.393, 0.447] | 0.688 [0.673, 0.701] | 0.715 · 0.475 | 0.632 · 0.616 | 0.418 · 0.267 | 0.627 · 0.234 | 0.757 · 0.424 |
| **six-head small ResNet, AdamW, MGDA** | 0.662 [0.644, 0.680] | 0.408 [0.381, 0.442] | 0.711 [0.693, 0.728] | 0.598 · 0.386 | 0.787 · 0.610 | 0.577 · 0.523 | 0.657 · 0.214 | 0.646 · 0.395 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.663 [0.645, 0.681] | 0.473 [0.452, 0.503] | 0.714 [0.697, 0.730] | 0.765 · 0.581 | 0.717 · 0.573 | 0.522 · 0.350 | 0.615 · 0.262 | 0.674 · 0.380 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.640 [0.623, 0.654] | 0.416 [0.396, 0.450] | 0.704 [0.691, 0.717] | 0.733 · 0.564 | 0.767 · 0.655 | 0.500 · 0.476 | 0.615 · 0.264 | 0.591 · 0.270 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.661 [0.644, 0.680] | 0.427 [0.404, 0.458] | 0.689 [0.673, 0.706] | 0.627 · 0.487 | 0.731 · 0.616 | 0.563 · 0.510 | 0.615 · 0.208 | 0.754 · 0.345 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.685 [0.665, 0.705] | 0.471 [0.445, 0.498] | 0.733 [0.719, 0.748] | 0.578 · 0.519 | 0.791 · 0.597 | 0.624 · 0.548 | 0.631 · 0.285 | 0.732 · 0.429 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.654 [0.638, 0.669] | 0.427 [0.404, 0.457] | 0.710 [0.694, 0.724] | 0.675 · 0.496 | 0.724 · 0.493 | 0.500 · 0.522 | 0.591 · 0.213 | 0.749 · 0.422 |
| **six-head small ResNet, AdamW, UPGrad** | 0.683 [0.668, 0.697] | 0.465 [0.444, 0.493] | 0.724 [0.713, 0.736] | 0.716 · 0.526 | 0.743 · 0.620 | 0.502 · 0.526 | 0.597 · 0.368 | 0.751 · 0.431 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.524 · 0.499 | 0.345 · 0.012 | 0.431 · 0.495 | 0.494 · 0.090 |
| **six-head small ResNet, AdamW, MGDA** | 0.498 · 0.372 | 0.444 · 0.005 | 0.476 · 0.491 | 0.533 · 0.118 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.520 · 0.473 | 0.456 · 0.005 | 0.437 · 0.553 | 0.496 · 0.114 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.527 · 0.456 | 0.406 · 0.004 | 0.427 · 0.575 | 0.492 · 0.124 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.498 · 0.398 | 0.444 · 0.004 | 0.445 · 0.535 | 0.543 · 0.119 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.579 · 0.461 | 0.414 · 0.004 | 0.488 · 0.549 | 0.486 · 0.111 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.539 · 0.477 | 0.428 · 0.005 | 0.431 · 0.520 | 0.492 · 0.115 |
| **six-head small ResNet, AdamW, UPGrad** | 0.577 · 0.478 | 0.448 · 0.005 | 0.539 · 0.544 | 0.520 · 0.113 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.703 [0.689, 0.717] | 0.852 [0.846, 0.859] | 0.762 [0.752, 0.771] | 0.633 · 0.838 | 0.678 · 0.876 | 0.772 · 0.913 | 0.673 · 0.795 | 0.714 · 0.877 |
| **six-head small ResNet, AdamW, MGDA** | 0.684 [0.671, 0.697] | 0.840 [0.831, 0.849] | 0.743 [0.732, 0.755] | 0.682 · 0.820 | 0.690 · 0.863 | 0.671 · 0.875 | 0.671 · 0.771 | 0.714 · 0.856 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.687 [0.673, 0.702] | 0.844 [0.835, 0.853] | 0.752 [0.741, 0.763] | 0.642 · 0.859 | 0.644 · 0.866 | 0.765 · 0.923 | 0.685 · 0.792 | 0.689 · 0.836 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.676 [0.656, 0.695] | 0.838 [0.827, 0.849] | 0.730 [0.714, 0.746] | 0.662 · 0.830 | 0.648 · 0.864 | 0.731 · 0.865 | 0.617 · 0.774 | 0.698 · 0.867 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.693 [0.678, 0.707] | 0.839 [0.830, 0.848] | 0.746 [0.732, 0.759] | 0.684 · 0.878 | 0.695 · 0.871 | 0.748 · 0.909 | 0.667 · 0.766 | 0.685 · 0.860 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.660 [0.643, 0.677] | 0.834 [0.826, 0.843] | 0.744 [0.732, 0.756] | 0.634 · 0.828 | 0.663 · 0.869 | 0.741 · 0.891 | 0.654 · 0.770 | 0.646 · 0.842 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.643 [0.625, 0.662] | 0.804 [0.793, 0.816] | 0.704 [0.689, 0.718] | 0.641 · 0.839 | 0.603 · 0.822 | 0.669 · 0.875 | 0.635 · 0.791 | 0.680 · 0.744 |
| **six-head small ResNet, AdamW, UPGrad** | 0.697 [0.682, 0.712] | 0.851 [0.845, 0.858] | 0.767 [0.757, 0.776] | 0.695 · 0.862 | 0.684 · 0.874 | 0.734 · 0.909 | 0.677 · 0.774 | 0.710 · 0.867 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.514 · 0.621 | 0.496 · 0.950 | 0.511 · 0.371 | 0.563 · 0.718 |
| **six-head small ResNet, AdamW, MGDA** | 0.514 · 0.550 | 0.543 · 0.970 | 0.522 · 0.434 | 0.454 · 0.686 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.544 · 0.559 | 0.498 · 0.957 | 0.523 · 0.424 | 0.522 · 0.681 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.488 · 0.515 | 0.595 · 0.974 | 0.535 · 0.358 | 0.551 · 0.708 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.512 · 0.534 | 0.490 · 0.947 | 0.527 · 0.407 | 0.537 · 0.744 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.478 · 0.532 | 0.494 · 0.933 | 0.496 · 0.417 | 0.496 · 0.711 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.510 · 0.549 | 0.510 · 0.956 | 0.500 · 0.379 | 0.467 · 0.659 |
| **six-head small ResNet, AdamW, UPGrad** | 0.517 · 0.546 | 0.551 · 0.949 | 0.531 · 0.467 | 0.501 · 0.695 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.611 [0.594, 0.628] | 0.659 [0.639, 0.682] | 0.649 [0.634, 0.664] | 0.589 · 0.687 | 0.576 · 0.652 | 0.686 · 0.804 | 0.514 · 0.574 | 0.627 · 0.603 |
| **six-head small ResNet, AdamW, MGDA** | 0.580 [0.564, 0.598] | 0.634 [0.616, 0.658] | 0.635 [0.618, 0.652] | 0.616 · 0.705 | 0.579 · 0.674 | 0.504 · 0.670 | 0.554 · 0.552 | 0.657 · 0.643 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.627 [0.609, 0.644] | 0.625 [0.604, 0.651] | 0.636 [0.621, 0.652] | 0.611 · 0.722 | 0.597 · 0.635 | 0.679 · 0.832 | 0.574 · 0.546 | 0.660 · 0.594 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.597 [0.573, 0.622] | 0.613 [0.586, 0.643] | 0.607 [0.584, 0.630] | 0.620 · 0.710 | 0.604 · 0.633 | 0.625 · 0.656 | 0.509 · 0.499 | 0.585 · 0.580 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.600 [0.583, 0.619] | 0.640 [0.618, 0.664] | 0.633 [0.613, 0.653] | 0.613 · 0.745 | 0.617 · 0.682 | 0.649 · 0.779 | 0.507 · 0.525 | 0.641 · 0.628 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.574 [0.553, 0.595] | 0.635 [0.616, 0.656] | 0.625 [0.607, 0.644] | 0.568 · 0.731 | 0.582 · 0.690 | 0.617 · 0.805 | 0.542 · 0.541 | 0.620 · 0.511 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.574 [0.552, 0.595] | 0.599 [0.580, 0.625] | 0.603 [0.585, 0.620] | 0.589 · 0.721 | 0.616 · 0.703 | 0.500 · 0.651 | 0.575 · 0.520 | 0.601 · 0.621 |
| **six-head small ResNet, AdamW, UPGrad** | 0.604 [0.586, 0.623] | 0.645 [0.628, 0.669] | 0.655 [0.639, 0.670] | 0.637 · 0.717 | 0.577 · 0.668 | 0.609 · 0.804 | 0.560 · 0.531 | 0.653 · 0.632 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.514 · 0.621 | 0.511 · 0.371 | 0.563 · 0.718 |
| **six-head small ResNet, AdamW, MGDA** | 0.514 · 0.550 | 0.522 · 0.434 | 0.454 · 0.686 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.544 · 0.559 | 0.523 · 0.424 | 0.522 · 0.681 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.488 · 0.515 | 0.535 · 0.358 | 0.551 · 0.708 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.512 · 0.534 | 0.527 · 0.407 | 0.537 · 0.744 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.478 · 0.532 | 0.496 · 0.417 | 0.496 · 0.711 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.510 · 0.549 | 0.500 · 0.379 | 0.467 · 0.659 |
| **six-head small ResNet, AdamW, UPGrad** | 0.517 · 0.546 | 0.531 · 0.467 | 0.501 · 0.695 |
