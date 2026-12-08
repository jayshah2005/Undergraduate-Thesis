# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_lr0.0003_wd0.0001`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, UPGrad: seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.890 [0.879, 0.900] | 0.965 [0.959, 0.971] | 0.986 [0.983, 0.988] | 0.560 · 0.635 | 0.980 · 1.000 | 1.000 · 1.000 | 0.980 · 0.990 | 0.930 · 0.994 |
| **six-head small ResNet, AdamW, MGDA** | 0.849 [0.834, 0.864] | 0.879 [0.868, 0.890] | 0.947 [0.942, 0.953] | 0.620 · 0.625 | 0.960 · 0.995 | 0.965 · 0.991 | 0.920 · 0.932 | 0.780 · 0.987 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.735 [0.717, 0.753] | 0.863 [0.847, 0.879] | 0.936 [0.928, 0.944] | 0.390 · 0.528 | 0.855 · 0.902 | 0.975 · 0.991 | 0.845 · 0.928 | 0.615 · 0.848 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.804 [0.788, 0.820] | 0.901 [0.889, 0.913] | 0.951 [0.944, 0.958] | 0.395 · 0.465 | 0.950 · 0.984 | 0.959 · 0.999 | 0.795 · 0.943 | 0.920 · 0.992 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.844 [0.826, 0.861] | 0.907 [0.893, 0.920] | 0.950 [0.943, 0.957] | 0.595 · 0.724 | 0.965 · 0.991 | 0.990 · 0.999 | 0.820 · 0.971 | 0.850 · 0.955 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.853 [0.838, 0.868] | 0.862 [0.849, 0.874] | 0.931 [0.924, 0.938] | 0.530 · 0.524 | 0.955 · 0.985 | 0.985 · 0.999 | 0.920 · 0.930 | 0.875 · 0.962 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.785 [0.769, 0.802] | 0.887 [0.873, 0.902] | 0.944 [0.936, 0.952] | 0.485 · 0.624 | 0.985 · 0.999 | 0.995 · 0.997 | 0.735 · 0.954 | 0.730 · 0.886 |
| **six-head small ResNet, AdamW, UPGrad** | 0.894 [0.882, 0.905] | 0.953 [0.947, 0.959] | 0.980 [0.977, 0.982] | 0.585 · 0.609 | 0.975 · 1.000 | 0.990 · 1.000 | 0.975 · 0.991 | 0.945 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.596 [0.580, 0.613] | 0.485 [0.466, 0.510] | 0.654 [0.638, 0.671] | 0.547 · 0.559 | 0.680 · 0.608 | 0.510 · 0.481 | 0.554 · 0.296 | 0.687 · 0.455 |
| **six-head small ResNet, AdamW, MGDA** | 0.552 [0.534, 0.569] | 0.425 [0.403, 0.455] | 0.606 [0.589, 0.621] | 0.535 · 0.540 | 0.620 · 0.657 | 0.495 · 0.577 | 0.511 · 0.261 | 0.611 · 0.453 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.599 [0.582, 0.615] | 0.400 [0.389, 0.423] | 0.623 [0.610, 0.636] | 0.614 · 0.556 | 0.681 · 0.534 | 0.489 · 0.576 | 0.535 · 0.202 | 0.692 · 0.435 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.622 [0.599, 0.645] | 0.463 [0.445, 0.490] | 0.659 [0.641, 0.676] | 0.541 · 0.478 | 0.701 · 0.615 | 0.533 · 0.444 | 0.564 · 0.256 | 0.680 · 0.432 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.581 [0.564, 0.598] | 0.471 [0.451, 0.495] | 0.625 [0.611, 0.638] | 0.573 · 0.571 | 0.703 · 0.642 | 0.501 · 0.417 | 0.529 · 0.210 | 0.684 · 0.435 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.595 [0.575, 0.614] | 0.442 [0.420, 0.476] | 0.630 [0.614, 0.645] | 0.506 · 0.448 | 0.656 · 0.631 | 0.546 · 0.588 | 0.526 · 0.248 | 0.708 · 0.436 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.621 [0.604, 0.637] | 0.453 [0.432, 0.483] | 0.650 [0.635, 0.663] | 0.613 · 0.458 | 0.707 · 0.661 | 0.489 · 0.429 | 0.512 · 0.234 | 0.655 · 0.394 |
| **six-head small ResNet, AdamW, UPGrad** | 0.618 [0.602, 0.634] | 0.507 [0.483, 0.538] | 0.695 [0.681, 0.710] | 0.599 · 0.563 | 0.701 · 0.574 | 0.514 · 0.522 | 0.506 · 0.225 | 0.705 · 0.457 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.490 · 0.508 | 0.455 · 0.530 | 0.522 · 0.197 |
| **six-head small ResNet, AdamW, MGDA** | 0.517 · 0.441 | 0.422 · 0.487 | 0.506 · 0.112 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.477 · 0.361 | 0.462 · 0.489 | 0.552 · 0.161 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.530 · 0.428 | 0.478 · 0.523 | 0.494 · 0.119 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.443 · 0.348 | 0.435 · 0.578 | 0.478 · 0.097 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.550 · 0.491 | 0.427 · 0.511 | 0.534 · 0.137 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.544 · 0.490 | 0.500 · 0.510 | 0.557 · 0.145 |
| **six-head small ResNet, AdamW, UPGrad** | 0.517 · 0.565 | 0.451 · 0.517 | 0.543 · 0.152 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.622 [0.606, 0.638] | 0.427 [0.405, 0.455] | 0.694 [0.678, 0.708] | 0.539 · 0.532 | 0.672 · 0.567 | 0.524 · 0.477 | 0.642 · 0.294 | 0.720 · 0.355 |
| **six-head small ResNet, AdamW, MGDA** | 0.593 [0.576, 0.609] | 0.369 [0.349, 0.401] | 0.669 [0.653, 0.683] | 0.657 · 0.511 | 0.656 · 0.651 | 0.496 · 0.521 | 0.575 · 0.251 | 0.598 · 0.371 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.670 [0.655, 0.684] | 0.384 [0.372, 0.406] | 0.715 [0.704, 0.726] | 0.739 · 0.550 | 0.758 · 0.531 | 0.468 · 0.328 | 0.618 · 0.195 | 0.780 · 0.434 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.690 [0.669, 0.712] | 0.448 [0.430, 0.475] | 0.748 [0.734, 0.763] | 0.645 · 0.459 | 0.776 · 0.608 | 0.587 · 0.442 | 0.613 · 0.243 | 0.757 · 0.432 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.613 [0.594, 0.630] | 0.364 [0.346, 0.390] | 0.658 [0.644, 0.673] | 0.573 · 0.489 | 0.753 · 0.610 | 0.477 · 0.268 | 0.625 · 0.203 | 0.696 · 0.331 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.636 [0.616, 0.655] | 0.364 [0.348, 0.387] | 0.669 [0.654, 0.685] | 0.596 · 0.430 | 0.645 · 0.371 | 0.529 · 0.419 | 0.581 · 0.236 | 0.795 · 0.434 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.677 [0.662, 0.691] | 0.415 [0.394, 0.448] | 0.690 [0.677, 0.703] | 0.722 · 0.439 | 0.795 · 0.650 | 0.472 · 0.342 | 0.547 · 0.207 | 0.741 · 0.385 |
| **six-head small ResNet, AdamW, UPGrad** | 0.681 [0.665, 0.697] | 0.472 [0.447, 0.505] | 0.744 [0.731, 0.757] | 0.732 · 0.553 | 0.754 · 0.562 | 0.509 · 0.378 | 0.582 · 0.211 | 0.769 · 0.448 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.490 · 0.508 | 0.325 · 0.005 | 0.455 · 0.530 | 0.522 · 0.197 |
| **six-head small ResNet, AdamW, MGDA** | 0.517 · 0.441 | 0.410 · 0.008 | 0.422 · 0.487 | 0.506 · 0.112 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.477 · 0.361 | 0.482 · 0.013 | 0.462 · 0.489 | 0.552 · 0.161 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.530 · 0.428 | 0.478 · 0.005 | 0.478 · 0.523 | 0.494 · 0.119 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.443 · 0.348 | 0.857 · 0.024 | 0.435 · 0.578 | 0.478 · 0.097 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.550 · 0.491 | 0.416 · 0.007 | 0.427 · 0.511 | 0.534 · 0.137 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.544 · 0.490 | 0.466 · 0.004 | 0.500 · 0.510 | 0.557 · 0.145 |
| **six-head small ResNet, AdamW, UPGrad** | 0.517 · 0.565 | 0.436 · 0.016 | 0.451 · 0.517 | 0.543 · 0.152 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.679 [0.666, 0.693] | 0.828 [0.820, 0.836] | 0.739 [0.729, 0.750] | 0.670 · 0.823 | 0.700 · 0.847 | 0.706 · 0.863 | 0.660 · 0.779 | 0.676 · 0.861 |
| **six-head small ResNet, AdamW, MGDA** | 0.661 [0.643, 0.678] | 0.820 [0.810, 0.831] | 0.719 [0.706, 0.731] | 0.677 · 0.841 | 0.662 · 0.844 | 0.720 · 0.867 | 0.660 · 0.787 | 0.645 · 0.858 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.647 [0.635, 0.660] | 0.818 [0.806, 0.830] | 0.712 [0.702, 0.721] | 0.690 · 0.855 | 0.681 · 0.832 | 0.686 · 0.884 | 0.667 · 0.803 | 0.554 · 0.841 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.665 [0.647, 0.682] | 0.826 [0.813, 0.838] | 0.733 [0.719, 0.746] | 0.650 · 0.848 | 0.652 · 0.851 | 0.701 · 0.870 | 0.662 · 0.775 | 0.698 · 0.857 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.682 [0.667, 0.698] | 0.832 [0.822, 0.842] | 0.746 [0.734, 0.758] | 0.657 · 0.862 | 0.687 · 0.809 | 0.698 · 0.898 | 0.683 · 0.802 | 0.668 · 0.791 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.651 [0.634, 0.668] | 0.822 [0.813, 0.833] | 0.720 [0.707, 0.732] | 0.701 · 0.900 | 0.655 · 0.823 | 0.755 · 0.898 | 0.667 · 0.780 | 0.543 · 0.844 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.676 [0.661, 0.692] | 0.825 [0.815, 0.836] | 0.735 [0.722, 0.748] | 0.694 · 0.823 | 0.673 · 0.832 | 0.683 · 0.885 | 0.658 · 0.796 | 0.696 · 0.865 |
| **six-head small ResNet, AdamW, UPGrad** | 0.681 [0.667, 0.695] | 0.842 [0.834, 0.850] | 0.753 [0.741, 0.763] | 0.617 · 0.874 | 0.684 · 0.847 | 0.723 · 0.878 | 0.658 · 0.791 | 0.697 · 0.874 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.490 · 0.548 | 0.496 · 0.930 | 0.493 · 0.317 | 0.496 · 0.699 |
| **six-head small ResNet, AdamW, MGDA** | 0.500 · 0.541 | 0.584 · 0.953 | 0.502 · 0.321 | 0.488 · 0.714 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.543 · 0.532 | 0.496 · 0.948 | 0.464 · 0.306 | 0.454 · 0.712 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.469 · 0.535 | 0.533 · 0.948 | 0.501 · 0.364 | 0.472 · 0.686 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.521 · 0.563 | 0.576 · 0.955 | 0.522 · 0.438 | 0.476 · 0.694 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.494 · 0.568 | 0.584 · 0.950 | 0.446 · 0.302 | 0.535 · 0.707 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.495 · 0.546 | 0.531 · 0.950 | 0.520 · 0.381 | 0.490 · 0.693 |
| **six-head small ResNet, AdamW, UPGrad** | 0.497 · 0.543 | 0.498 · 0.942 | 0.547 · 0.418 | 0.462 · 0.729 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.567 [0.549, 0.583] | 0.635 [0.619, 0.653] | 0.624 [0.608, 0.640] | 0.592 · 0.722 | 0.603 · 0.630 | 0.560 · 0.751 | 0.495 · 0.531 | 0.604 · 0.559 |
| **six-head small ResNet, AdamW, MGDA** | 0.584 [0.565, 0.603] | 0.630 [0.609, 0.654] | 0.612 [0.595, 0.628] | 0.604 · 0.739 | 0.600 · 0.669 | 0.600 · 0.666 | 0.571 · 0.594 | 0.631 · 0.569 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.562 [0.548, 0.577] | 0.612 [0.593, 0.633] | 0.586 [0.573, 0.599] | 0.660 · 0.755 | 0.577 · 0.670 | 0.524 · 0.742 | 0.562 · 0.571 | 0.542 · 0.545 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.564 [0.544, 0.584] | 0.629 [0.605, 0.657] | 0.625 [0.606, 0.643] | 0.541 · 0.725 | 0.543 · 0.626 | 0.616 · 0.739 | 0.554 · 0.573 | 0.630 · 0.583 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.601 [0.583, 0.620] | 0.646 [0.628, 0.668] | 0.651 [0.636, 0.666] | 0.604 · 0.734 | 0.578 · 0.652 | 0.572 · 0.733 | 0.575 · 0.603 | 0.669 · 0.583 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.568 [0.548, 0.589] | 0.627 [0.608, 0.649] | 0.612 [0.597, 0.627] | 0.613 · 0.809 | 0.587 · 0.662 | 0.682 · 0.825 | 0.554 · 0.520 | 0.485 · 0.557 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.582 [0.564, 0.600] | 0.636 [0.613, 0.661] | 0.635 [0.618, 0.652] | 0.626 · 0.761 | 0.605 · 0.651 | 0.528 · 0.758 | 0.533 · 0.545 | 0.655 · 0.620 |
| **six-head small ResNet, AdamW, UPGrad** | 0.593 [0.575, 0.612] | 0.657 [0.639, 0.677] | 0.642 [0.626, 0.659] | 0.576 · 0.750 | 0.584 · 0.632 | 0.601 · 0.760 | 0.549 · 0.563 | 0.619 · 0.662 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.490 · 0.548 | 0.493 · 0.317 | 0.496 · 0.699 |
| **six-head small ResNet, AdamW, MGDA** | 0.500 · 0.541 | 0.502 · 0.321 | 0.488 · 0.714 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.543 · 0.532 | 0.464 · 0.306 | 0.454 · 0.712 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.469 · 0.535 | 0.501 · 0.364 | 0.472 · 0.686 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.521 · 0.563 | 0.522 · 0.438 | 0.476 · 0.694 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.494 · 0.568 | 0.446 · 0.302 | 0.535 · 0.707 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.495 · 0.546 | 0.520 · 0.381 | 0.490 · 0.693 |
| **six-head small ResNet, AdamW, UPGrad** | 0.497 · 0.543 | 0.547 · 0.418 | 0.462 · 0.729 |
