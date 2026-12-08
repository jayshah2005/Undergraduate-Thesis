# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on folds 3, 4; seeds 0–4 on folds 1, 2, 5
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5
- six-head small ResNet, AdamW, UPGrad: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.899 [0.886, 0.912] | 0.967 [0.962, 0.972] | 0.985 [0.982, 0.988] | 0.565 · 0.624 | 0.980 · 1.000 | 0.995 · 1.000 | 0.980 · 0.998 | 0.975 · 1.000 |
| **six-head small ResNet, AdamW, MGDA** | 0.853 [0.837, 0.868] | 0.898 [0.884, 0.910] | 0.959 [0.953, 0.964] | 0.560 · 0.629 | 0.940 · 0.982 | 0.995 · 1.000 | 0.880 · 0.947 | 0.890 · 0.984 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.826 [0.808, 0.843] | 0.908 [0.894, 0.921] | 0.958 [0.951, 0.964] | 0.600 · 0.641 | 0.910 · 0.992 | 0.965 · 0.985 | 0.825 · 0.915 | 0.830 · 0.994 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.822 [0.806, 0.839] | 0.904 [0.892, 0.916] | 0.959 [0.952, 0.964] | 0.495 · 0.655 | 0.965 · 0.998 | 0.965 · 0.997 | 0.820 · 0.959 | 0.865 · 0.985 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.844 [0.831, 0.857] | 0.896 [0.884, 0.907] | 0.945 [0.939, 0.951] | 0.595 · 0.697 | 0.945 · 0.982 | 0.980 · 0.999 | 0.730 · 0.906 | 0.970 · 0.997 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.777 [0.758, 0.794] | 0.845 [0.833, 0.856] | 0.924 [0.917, 0.930] | 0.465 · 0.575 | 0.835 · 0.948 | 0.985 · 0.988 | 0.765 · 0.890 | 0.835 · 0.989 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.878 [0.863, 0.892] | 0.926 [0.914, 0.938] | 0.964 [0.957, 0.970] | 0.675 · 0.669 | 0.975 · 0.985 | 0.960 · 0.993 | 0.885 · 0.940 | 0.895 · 0.994 |
| **six-head small ResNet, AdamW, UPGrad** | 0.897 [0.889, 0.905] | 0.967 [0.964, 0.970] | 0.984 [0.982, 0.986] | 0.525 · 0.612 | 0.995 · 1.000 | 0.980 · 0.999 | 0.995 · 0.995 | 0.990 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.614 [0.598, 0.631] | 0.468 [0.449, 0.494] | 0.666 [0.651, 0.680] | 0.527 · 0.515 | 0.701 · 0.588 | 0.510 · 0.468 | 0.573 · 0.207 | 0.702 · 0.442 |
| **six-head small ResNet, AdamW, MGDA** | 0.572 [0.550, 0.593] | 0.400 [0.386, 0.422] | 0.624 [0.609, 0.638] | 0.433 · 0.330 | 0.654 · 0.647 | 0.500 · 0.558 | 0.516 · 0.366 | 0.705 · 0.414 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.624 [0.610, 0.639] | 0.495 [0.478, 0.517] | 0.675 [0.664, 0.686] | 0.692 · 0.564 | 0.705 · 0.576 | 0.505 · 0.520 | 0.506 · 0.182 | 0.700 · 0.428 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.680 [0.666, 0.694] | 0.506 [0.478, 0.540] | 0.713 [0.699, 0.726] | 0.680 · 0.569 | 0.693 · 0.626 | 0.700 · 0.589 | 0.498 · 0.248 | 0.691 · 0.458 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.570 [0.553, 0.585] | 0.473 [0.454, 0.497] | 0.644 [0.627, 0.659] | 0.600 · 0.562 | 0.701 · 0.622 | 0.500 · 0.555 | 0.565 · 0.243 | 0.506 · 0.432 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.619 [0.599, 0.638] | 0.480 [0.450, 0.512] | 0.652 [0.635, 0.669] | 0.571 · 0.388 | 0.649 · 0.662 | 0.526 · 0.475 | 0.579 · 0.217 | 0.713 · 0.505 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.669 [0.655, 0.682] | 0.461 [0.441, 0.488] | 0.683 [0.668, 0.697] | 0.692 · 0.547 | 0.699 · 0.567 | 0.708 · 0.694 | 0.524 · 0.219 | 0.702 · 0.433 |
| **six-head small ResNet, AdamW, UPGrad** | 0.597 [0.573, 0.622] | 0.451 [0.424, 0.488] | 0.634 [0.613, 0.657] | 0.572 · 0.501 | 0.721 · 0.609 | 0.523 · 0.470 | 0.558 · 0.238 | 0.655 · 0.405 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.544 · 0.516 | 0.471 · 0.522 | 0.533 · 0.112 |
| **six-head small ResNet, AdamW, MGDA** | 0.486 · 0.468 | 0.502 · 0.505 | 0.543 · 0.163 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.543 · 0.519 | 0.428 · 0.528 | 0.500 · 0.119 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.559 · 0.538 | 0.512 · 0.507 | 0.493 · 0.129 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.549 · 0.551 | 0.423 · 0.494 | 0.504 · 0.148 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.534 · 0.518 | 0.524 · 0.554 | 0.516 · 0.118 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.508 · 0.486 | 0.500 · 0.463 | 0.493 · 0.106 |
| **six-head small ResNet, AdamW, UPGrad** | 0.489 · 0.436 | 0.501 · 0.525 | 0.500 · 0.106 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.637 [0.621, 0.653] | 0.407 [0.386, 0.432] | 0.695 [0.682, 0.707] | 0.540 · 0.463 | 0.699 · 0.566 | 0.524 · 0.443 | 0.635 · 0.194 | 0.732 · 0.353 |
| **six-head small ResNet, AdamW, MGDA** | 0.622 [0.601, 0.642] | 0.346 [0.331, 0.367] | 0.672 [0.656, 0.686] | 0.512 · 0.271 | 0.716 · 0.624 | 0.500 · 0.533 | 0.569 · 0.353 | 0.778 · 0.403 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.693 [0.679, 0.706] | 0.476 [0.460, 0.499] | 0.742 [0.732, 0.753] | 0.780 · 0.557 | 0.790 · 0.565 | 0.512 · 0.514 | 0.582 · 0.169 | 0.781 · 0.425 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.748 [0.734, 0.760] | 0.493 [0.468, 0.526] | 0.778 [0.768, 0.787] | 0.762 · 0.556 | 0.776 · 0.613 | 0.772 · 0.582 | 0.551 · 0.231 | 0.756 · 0.450 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.622 [0.607, 0.637] | 0.429 [0.409, 0.456] | 0.699 [0.684, 0.715] | 0.669 · 0.532 | 0.791 · 0.612 | 0.500 · 0.542 | 0.645 · 0.236 | 0.525 · 0.390 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.675 [0.656, 0.692] | 0.397 [0.376, 0.427] | 0.711 [0.696, 0.726] | 0.671 · 0.375 | 0.692 · 0.432 | 0.535 · 0.470 | 0.634 · 0.215 | 0.798 · 0.501 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.752 [0.739, 0.764] | 0.452 [0.433, 0.477] | 0.763 [0.752, 0.773] | 0.769 · 0.531 | 0.787 · 0.556 | 0.774 · 0.682 | 0.615 · 0.206 | 0.786 · 0.430 |
| **six-head small ResNet, AdamW, UPGrad** | 0.632 [0.610, 0.654] | 0.364 [0.343, 0.393] | 0.670 [0.649, 0.689] | 0.616 · 0.467 | 0.769 · 0.593 | 0.517 · 0.389 | 0.629 · 0.223 | 0.665 · 0.272 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.544 · 0.516 | 0.329 · 0.005 | 0.471 · 0.522 | 0.533 · 0.112 |
| **six-head small ResNet, AdamW, MGDA** | 0.486 · 0.468 | 0.448 · 0.006 | 0.502 · 0.505 | 0.543 · 0.163 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.543 · 0.519 | 0.498 · 0.004 | 0.428 · 0.528 | 0.500 · 0.119 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.559 · 0.538 | 0.480 · 0.005 | 0.512 · 0.507 | 0.493 · 0.129 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.549 · 0.551 | 0.382 · 0.005 | 0.423 · 0.494 | 0.504 · 0.148 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.534 · 0.518 | 0.444 · 0.004 | 0.524 · 0.554 | 0.516 · 0.118 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.508 · 0.486 | 0.492 · 0.005 | 0.500 · 0.463 | 0.493 · 0.106 |
| **six-head small ResNet, AdamW, UPGrad** | 0.489 · 0.436 | 0.398 · 0.004 | 0.501 · 0.525 | 0.500 · 0.106 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.688 [0.673, 0.704] | 0.844 [0.835, 0.853] | 0.743 [0.730, 0.756] | 0.682 · 0.885 | 0.666 · 0.838 | 0.740 · 0.912 | 0.671 · 0.788 | 0.728 · 0.874 |
| **six-head small ResNet, AdamW, MGDA** | 0.659 [0.644, 0.673] | 0.829 [0.818, 0.839] | 0.739 [0.727, 0.751] | 0.605 · 0.847 | 0.688 · 0.833 | 0.732 · 0.910 | 0.613 · 0.785 | 0.686 · 0.788 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.694 [0.680, 0.706] | 0.853 [0.845, 0.861] | 0.758 [0.747, 0.769] | 0.664 · 0.835 | 0.684 · 0.863 | 0.711 · 0.891 | 0.677 · 0.811 | 0.720 · 0.885 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.681 [0.664, 0.697] | 0.834 [0.825, 0.844] | 0.745 [0.733, 0.755] | 0.597 · 0.778 | 0.683 · 0.855 | 0.748 · 0.925 | 0.635 · 0.758 | 0.724 · 0.889 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.692 [0.676, 0.707] | 0.838 [0.830, 0.846] | 0.736 [0.722, 0.749] | 0.665 · 0.857 | 0.688 · 0.846 | 0.756 · 0.893 | 0.669 · 0.762 | 0.675 · 0.843 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.684 [0.664, 0.701] | 0.842 [0.832, 0.853] | 0.736 [0.721, 0.750] | 0.640 · 0.846 | 0.678 · 0.837 | 0.765 · 0.894 | 0.669 · 0.803 | 0.675 · 0.880 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.677 [0.661, 0.692] | 0.832 [0.823, 0.841] | 0.722 [0.708, 0.734] | 0.672 · 0.836 | 0.620 · 0.853 | 0.738 · 0.894 | 0.669 · 0.802 | 0.701 · 0.871 |
| **six-head small ResNet, AdamW, UPGrad** | 0.688 [0.670, 0.706] | 0.843 [0.834, 0.853] | 0.753 [0.738, 0.766] | 0.641 · 0.843 | 0.678 · 0.852 | 0.725 · 0.901 | 0.665 · 0.779 | 0.695 · 0.856 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.495 · 0.506 | 0.531 · 0.955 | 0.500 · 0.341 | 0.524 · 0.730 |
| **six-head small ResNet, AdamW, MGDA** | 0.437 · 0.482 | 0.498 · 0.953 | 0.540 · 0.445 | 0.494 · 0.711 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.501 · 0.539 | 0.490 · 0.967 | 0.531 · 0.417 | 0.516 · 0.720 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.503 · 0.584 | 0.518 · 0.942 | 0.520 · 0.476 | 0.559 · 0.764 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.487 · 0.516 | 0.498 · 0.945 | 0.483 · 0.348 | 0.560 · 0.727 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.503 · 0.592 | 0.543 · 0.969 | 0.516 · 0.366 | 0.525 · 0.732 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.491 · 0.529 | 0.500 · 0.966 | 0.502 · 0.362 | 0.557 · 0.733 |
| **six-head small ResNet, AdamW, UPGrad** | 0.501 · 0.569 | 0.494 · 0.946 | 0.529 · 0.379 | 0.511 · 0.717 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.580 [0.561, 0.599] | 0.646 [0.620, 0.674] | 0.628 [0.609, 0.647] | 0.558 · 0.756 | 0.593 · 0.661 | 0.631 · 0.793 | 0.546 · 0.556 | 0.638 · 0.625 |
| **six-head small ResNet, AdamW, MGDA** | 0.579 [0.561, 0.598] | 0.637 [0.615, 0.660] | 0.631 [0.616, 0.648] | 0.538 · 0.717 | 0.584 · 0.610 | 0.618 · 0.779 | 0.549 · 0.583 | 0.651 · 0.628 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.584 [0.568, 0.599] | 0.655 [0.636, 0.676] | 0.649 [0.634, 0.665] | 0.590 · 0.729 | 0.590 · 0.662 | 0.577 · 0.744 | 0.514 · 0.583 | 0.633 · 0.650 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.607 [0.589, 0.626] | 0.672 [0.652, 0.693] | 0.649 [0.634, 0.663] | 0.595 · 0.714 | 0.591 · 0.652 | 0.623 · 0.827 | 0.543 · 0.547 | 0.652 · 0.680 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.580 [0.561, 0.598] | 0.634 [0.613, 0.657] | 0.609 [0.588, 0.629] | 0.583 · 0.729 | 0.584 · 0.638 | 0.661 · 0.757 | 0.501 · 0.499 | 0.560 · 0.513 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.586 [0.565, 0.608] | 0.639 [0.613, 0.666] | 0.616 [0.596, 0.636] | 0.555 · 0.708 | 0.582 · 0.632 | 0.679 · 0.753 | 0.530 · 0.602 | 0.594 · 0.662 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.572 [0.555, 0.589] | 0.637 [0.616, 0.659] | 0.613 [0.596, 0.631] | 0.591 · 0.739 | 0.519 · 0.681 | 0.628 · 0.751 | 0.523 · 0.581 | 0.616 · 0.640 |
| **six-head small ResNet, AdamW, UPGrad** | 0.587 [0.564, 0.610] | 0.639 [0.614, 0.667] | 0.638 [0.617, 0.659] | 0.594 · 0.718 | 0.576 · 0.589 | 0.616 · 0.761 | 0.532 · 0.578 | 0.554 · 0.535 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.495 · 0.506 | 0.500 · 0.341 | 0.524 · 0.730 |
| **six-head small ResNet, AdamW, MGDA** | 0.437 · 0.482 | 0.540 · 0.445 | 0.494 · 0.711 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.501 · 0.539 | 0.531 · 0.417 | 0.516 · 0.720 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.503 · 0.584 | 0.520 · 0.476 | 0.559 · 0.764 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.487 · 0.516 | 0.483 · 0.348 | 0.560 · 0.727 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.503 · 0.592 | 0.516 · 0.366 | 0.525 · 0.732 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.491 · 0.529 | 0.502 · 0.362 | 0.557 · 0.733 |
| **six-head small ResNet, AdamW, UPGrad** | 0.501 · 0.569 | 0.529 · 0.379 | 0.511 · 0.717 |
