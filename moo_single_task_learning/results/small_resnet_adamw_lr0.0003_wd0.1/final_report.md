# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_lr0.0003_wd0.1`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5
- six-head small ResNet, AdamW, UPGrad: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.877 [0.865, 0.889] | 0.958 [0.953, 0.964] | 0.982 [0.979, 0.985] | 0.570 · 0.638 | 0.985 · 1.000 | 0.990 · 0.999 | 0.955 · 0.989 | 0.885 · 0.988 |
| **six-head small ResNet, AdamW, MGDA** | 0.863 [0.847, 0.878] | 0.887 [0.876, 0.899] | 0.955 [0.949, 0.960] | 0.625 · 0.626 | 0.935 · 0.982 | 0.990 · 1.000 | 0.935 · 0.976 | 0.830 · 0.978 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.725 [0.706, 0.744] | 0.848 [0.831, 0.865] | 0.928 [0.919, 0.937] | 0.395 · 0.531 | 0.840 · 0.896 | 0.940 · 0.997 | 0.830 · 0.914 | 0.625 · 0.856 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.814 [0.800, 0.827] | 0.944 [0.935, 0.952] | 0.977 [0.972, 0.980] | 0.355 · 0.597 | 0.965 · 0.989 | 0.990 · 1.000 | 0.795 · 0.932 | 0.965 · 0.999 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.873 [0.856, 0.889] | 0.935 [0.923, 0.947] | 0.970 [0.963, 0.976] | 0.675 · 0.721 | 0.975 · 0.998 | 0.990 · 0.999 | 0.875 · 0.969 | 0.850 · 0.964 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.817 [0.800, 0.834] | 0.893 [0.883, 0.904] | 0.952 [0.946, 0.958] | 0.510 · 0.583 | 0.985 · 0.993 | 0.955 · 0.990 | 0.790 · 0.960 | 0.845 · 0.972 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.804 [0.787, 0.820] | 0.892 [0.881, 0.904] | 0.945 [0.939, 0.951] | 0.485 · 0.515 | 0.965 · 0.998 | 0.980 · 0.999 | 0.855 · 0.926 | 0.735 · 0.963 |
| **six-head small ResNet, AdamW, UPGrad** | 0.890 [0.878, 0.902] | 0.955 [0.949, 0.961] | 0.980 [0.977, 0.983] | 0.590 · 0.621 | 0.990 · 1.000 | 0.985 · 0.999 | 0.965 · 0.977 | 0.920 · 0.998 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.615 [0.596, 0.634] | 0.469 [0.449, 0.496] | 0.661 [0.647, 0.674] | 0.605 · 0.557 | 0.709 · 0.635 | 0.588 · 0.530 | 0.528 · 0.296 | 0.684 · 0.456 |
| **six-head small ResNet, AdamW, MGDA** | 0.548 [0.528, 0.568] | 0.415 [0.397, 0.441] | 0.610 [0.594, 0.625] | 0.386 · 0.381 | 0.638 · 0.636 | 0.536 · 0.466 | 0.519 · 0.257 | 0.622 · 0.408 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.586 [0.574, 0.597] | 0.423 [0.407, 0.446] | 0.627 [0.613, 0.640] | 0.511 · 0.513 | 0.691 · 0.588 | 0.500 · 0.529 | 0.533 · 0.256 | 0.687 · 0.428 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.615 [0.596, 0.633] | 0.426 [0.411, 0.447] | 0.624 [0.608, 0.639] | 0.521 · 0.478 | 0.640 · 0.592 | 0.654 · 0.465 | 0.524 · 0.294 | 0.705 · 0.424 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.549 [0.534, 0.564] | 0.382 [0.361, 0.412] | 0.561 [0.542, 0.581] | 0.488 · 0.512 | 0.713 · 0.633 | 0.501 · 0.424 | 0.525 · 0.243 | 0.522 · 0.301 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.635 [0.614, 0.656] | 0.469 [0.451, 0.493] | 0.673 [0.657, 0.688] | 0.603 · 0.523 | 0.719 · 0.607 | 0.597 · 0.530 | 0.468 · 0.194 | 0.695 · 0.436 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.597 [0.577, 0.616] | 0.473 [0.458, 0.495] | 0.657 [0.644, 0.670] | 0.593 · 0.533 | 0.693 · 0.635 | 0.462 · 0.430 | 0.526 · 0.213 | 0.682 · 0.427 |
| **six-head small ResNet, AdamW, UPGrad** | 0.648 [0.629, 0.668] | 0.470 [0.455, 0.493] | 0.680 [0.667, 0.692] | 0.673 · 0.560 | 0.701 · 0.664 | 0.550 · 0.486 | 0.564 · 0.261 | 0.704 · 0.452 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.457 · 0.418 | 0.466 · 0.515 | 0.527 · 0.142 |
| **six-head small ResNet, AdamW, MGDA** | 0.459 · 0.411 | 0.457 · 0.518 | 0.499 · 0.120 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.510 · 0.500 | 0.431 · 0.436 | 0.556 · 0.166 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.469 · 0.479 | 0.487 · 0.487 | 0.519 · 0.109 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.516 · 0.506 | 0.427 · 0.458 | 0.461 · 0.108 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.546 · 0.531 | 0.469 · 0.480 | 0.591 · 0.146 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.510 · 0.459 | 0.438 · 0.526 | 0.555 · 0.152 |
| **six-head small ResNet, AdamW, UPGrad** | 0.497 · 0.449 | 0.530 · 0.504 | 0.518 · 0.124 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.646 [0.626, 0.665] | 0.415 [0.394, 0.445] | 0.700 [0.686, 0.714] | 0.602 · 0.454 | 0.762 · 0.621 | 0.596 · 0.459 | 0.618 · 0.287 | 0.674 · 0.425 |
| **six-head small ResNet, AdamW, MGDA** | 0.586 [0.567, 0.606] | 0.355 [0.338, 0.382] | 0.658 [0.644, 0.672] | 0.382 · 0.301 | 0.720 · 0.625 | 0.568 · 0.455 | 0.565 · 0.244 | 0.664 · 0.352 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.637 [0.624, 0.649] | 0.359 [0.344, 0.383] | 0.670 [0.656, 0.683] | 0.609 · 0.439 | 0.722 · 0.433 | 0.447 · 0.323 | 0.627 · 0.241 | 0.765 · 0.424 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.685 [0.666, 0.703] | 0.391 [0.373, 0.413] | 0.698 [0.683, 0.711] | 0.583 · 0.445 | 0.715 · 0.585 | 0.716 · 0.448 | 0.598 · 0.277 | 0.785 · 0.416 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.605 [0.590, 0.620] | 0.315 [0.299, 0.342] | 0.620 [0.602, 0.638] | 0.560 · 0.502 | 0.784 · 0.619 | 0.477 · 0.272 | 0.622 · 0.240 | 0.575 · 0.234 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.695 [0.676, 0.714] | 0.443 [0.424, 0.469] | 0.745 [0.730, 0.760] | 0.699 · 0.500 | 0.811 · 0.600 | 0.587 · 0.416 | 0.517 · 0.178 | 0.778 · 0.434 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.640 [0.621, 0.659] | 0.434 [0.417, 0.457] | 0.706 [0.694, 0.719] | 0.595 · 0.479 | 0.783 · 0.622 | 0.454 · 0.348 | 0.581 · 0.198 | 0.762 · 0.424 |
| **six-head small ResNet, AdamW, UPGrad** | 0.711 [0.693, 0.728] | 0.448 [0.433, 0.472] | 0.744 [0.732, 0.755] | 0.749 · 0.538 | 0.791 · 0.651 | 0.597 · 0.463 | 0.629 · 0.242 | 0.750 · 0.444 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.457 · 0.418 | 0.367 · 0.006 | 0.466 · 0.515 | 0.527 · 0.142 |
| **six-head small ResNet, AdamW, MGDA** | 0.459 · 0.411 | 0.386 · 0.005 | 0.457 · 0.518 | 0.499 · 0.120 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.510 · 0.500 | 0.390 · 0.009 | 0.431 · 0.436 | 0.556 · 0.166 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.469 · 0.479 | 0.420 · 0.009 | 0.487 · 0.487 | 0.519 · 0.109 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.516 · 0.506 | 0.823 · 0.015 | 0.427 · 0.458 | 0.461 · 0.108 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.546 · 0.531 | 0.442 · 0.009 | 0.469 · 0.480 | 0.591 · 0.146 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.510 · 0.459 | 0.444 · 0.004 | 0.438 · 0.526 | 0.555 · 0.152 |
| **six-head small ResNet, AdamW, UPGrad** | 0.497 · 0.449 | 0.458 · 0.007 | 0.530 · 0.504 | 0.518 · 0.124 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.692 [0.678, 0.704] | 0.834 [0.826, 0.842] | 0.749 [0.739, 0.758] | 0.648 · 0.843 | 0.680 · 0.858 | 0.765 · 0.916 | 0.669 · 0.767 | 0.689 · 0.860 |
| **six-head small ResNet, AdamW, MGDA** | 0.691 [0.675, 0.707] | 0.830 [0.820, 0.841] | 0.746 [0.734, 0.758] | 0.641 · 0.825 | 0.696 · 0.855 | 0.762 · 0.907 | 0.694 · 0.787 | 0.680 · 0.862 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.673 [0.657, 0.689] | 0.833 [0.824, 0.841] | 0.724 [0.711, 0.737] | 0.650 · 0.820 | 0.656 · 0.828 | 0.640 · 0.818 | 0.669 · 0.828 | 0.711 · 0.847 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.674 [0.660, 0.687] | 0.827 [0.818, 0.837] | 0.739 [0.726, 0.752] | 0.675 · 0.836 | 0.677 · 0.850 | 0.689 · 0.874 | 0.665 · 0.771 | 0.665 · 0.838 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.682 [0.666, 0.698] | 0.835 [0.825, 0.845] | 0.737 [0.722, 0.752] | 0.649 · 0.878 | 0.707 · 0.879 | 0.698 · 0.869 | 0.681 · 0.796 | 0.687 · 0.801 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.664 [0.647, 0.681] | 0.821 [0.810, 0.832] | 0.724 [0.709, 0.737] | 0.613 · 0.809 | 0.700 · 0.842 | 0.711 · 0.895 | 0.660 · 0.796 | 0.669 · 0.865 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.687 [0.670, 0.704] | 0.839 [0.830, 0.848] | 0.746 [0.734, 0.758] | 0.650 · 0.863 | 0.675 · 0.838 | 0.775 · 0.892 | 0.671 · 0.814 | 0.673 · 0.873 |
| **six-head small ResNet, AdamW, UPGrad** | 0.668 [0.653, 0.682] | 0.842 [0.832, 0.852] | 0.749 [0.737, 0.760] | 0.573 · 0.874 | 0.692 · 0.876 | 0.765 · 0.908 | 0.662 · 0.784 | 0.629 · 0.793 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.527 · 0.563 | 0.496 · 0.938 | 0.511 · 0.352 | 0.493 · 0.672 |
| **six-head small ResNet, AdamW, MGDA** | 0.486 · 0.531 | 0.494 · 0.948 | 0.533 · 0.425 | 0.530 · 0.716 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.521 · 0.619 | 0.539 · 0.972 | 0.514 · 0.375 | 0.484 · 0.697 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.497 · 0.530 | 0.516 · 0.933 | 0.517 · 0.425 | 0.467 · 0.712 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.497 · 0.544 | 0.483 · 0.952 | 0.507 · 0.385 | 0.519 · 0.715 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.515 · 0.563 | 0.541 · 0.970 | 0.501 · 0.371 | 0.467 · 0.639 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.544 · 0.575 | 0.547 · 0.950 | 0.502 · 0.366 | 0.513 · 0.712 |
| **six-head small ResNet, AdamW, UPGrad** | 0.522 · 0.541 | 0.500 · 0.945 | 0.530 · 0.378 | 0.496 · 0.770 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.609 [0.594, 0.625] | 0.632 [0.615, 0.654] | 0.638 [0.624, 0.652] | 0.607 · 0.696 | 0.578 · 0.657 | 0.659 · 0.804 | 0.562 · 0.551 | 0.626 · 0.602 |
| **six-head small ResNet, AdamW, MGDA** | 0.610 [0.592, 0.628] | 0.654 [0.633, 0.676] | 0.646 [0.629, 0.662] | 0.565 · 0.721 | 0.596 · 0.673 | 0.707 · 0.766 | 0.580 · 0.561 | 0.631 · 0.634 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.562 [0.543, 0.580] | 0.622 [0.603, 0.643] | 0.604 [0.584, 0.623] | 0.593 · 0.731 | 0.570 · 0.654 | 0.489 · 0.544 | 0.500 · 0.586 | 0.608 · 0.534 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.577 [0.561, 0.592] | 0.646 [0.625, 0.669] | 0.635 [0.618, 0.652] | 0.604 · 0.735 | 0.571 · 0.635 | 0.525 · 0.720 | 0.569 · 0.580 | 0.626 · 0.607 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.573 [0.553, 0.592] | 0.631 [0.610, 0.655] | 0.623 [0.602, 0.644] | 0.561 · 0.742 | 0.610 · 0.664 | 0.548 · 0.700 | 0.529 · 0.558 | 0.643 · 0.635 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.574 [0.553, 0.595] | 0.607 [0.588, 0.632] | 0.617 [0.598, 0.635] | 0.531 · 0.696 | 0.621 · 0.591 | 0.583 · 0.734 | 0.556 · 0.557 | 0.633 · 0.582 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.614 [0.595, 0.634] | 0.647 [0.627, 0.670] | 0.639 [0.621, 0.656] | 0.606 · 0.750 | 0.587 · 0.666 | 0.687 · 0.812 | 0.562 · 0.566 | 0.641 · 0.630 |
| **six-head small ResNet, AdamW, UPGrad** | 0.602 [0.586, 0.618] | 0.663 [0.639, 0.690] | 0.638 [0.622, 0.654] | 0.552 · 0.744 | 0.590 · 0.671 | 0.679 · 0.784 | 0.555 · 0.564 | 0.612 · 0.556 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.527 · 0.563 | 0.511 · 0.352 | 0.493 · 0.672 |
| **six-head small ResNet, AdamW, MGDA** | 0.486 · 0.531 | 0.533 · 0.425 | 0.530 · 0.716 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.521 · 0.619 | 0.514 · 0.375 | 0.484 · 0.697 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.497 · 0.530 | 0.517 · 0.425 | 0.467 · 0.712 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.497 · 0.544 | 0.507 · 0.385 | 0.519 · 0.715 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.515 · 0.563 | 0.501 · 0.371 | 0.467 · 0.639 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.544 · 0.575 | 0.502 · 0.366 | 0.513 · 0.712 |
| **six-head small ResNet, AdamW, UPGrad** | 0.522 · 0.541 | 0.530 · 0.378 | 0.496 · 0.770 |
