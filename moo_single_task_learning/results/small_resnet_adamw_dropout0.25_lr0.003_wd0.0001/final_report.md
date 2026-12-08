# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.003_wd0.0001`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5
- six-head small ResNet, AdamW, MGDA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.865 [0.851, 0.878] | 0.956 [0.950, 0.962] | 0.980 [0.977, 0.983] | 0.605 · 0.732 | 0.990 · 0.998 | 0.995 · 1.000 | 0.850 · 0.932 | 0.885 · 1.000 |
| **six-head small ResNet, AdamW, MGDA** | 0.858 [0.842, 0.875] | 0.885 [0.869, 0.901] | 0.936 [0.929, 0.943] | 0.635 · 0.679 | 0.905 · 0.939 | 0.985 · 0.993 | 0.915 · 0.911 | 0.850 · 0.889 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.770 [0.754, 0.787] | 0.831 [0.816, 0.846] | 0.930 [0.924, 0.935] | 0.290 · 0.452 | 0.775 · 0.836 | 0.940 · 0.978 | 0.975 · 0.989 | 0.875 · 0.963 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.787 [0.769, 0.805] | 0.887 [0.873, 0.901] | 0.952 [0.945, 0.958] | 0.400 · 0.585 | 0.945 · 0.987 | 0.980 · 0.998 | 0.785 · 0.870 | 0.825 · 0.892 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.820 [0.803, 0.835] | 0.902 [0.892, 0.912] | 0.941 [0.936, 0.946] | 0.505 · 0.644 | 0.920 · 0.962 | 0.959 · 0.997 | 0.850 · 0.957 | 0.865 · 0.995 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.788 [0.774, 0.802] | 0.919 [0.907, 0.931] | 0.962 [0.956, 0.968] | 0.370 · 0.596 | 0.975 · 0.991 | 0.990 · 1.000 | 0.680 · 0.923 | 0.925 · 0.968 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.833 [0.818, 0.848] | 0.937 [0.925, 0.948] | 0.966 [0.959, 0.973] | 0.390 · 0.610 | 0.985 · 0.985 | 0.985 · 0.994 | 0.915 · 0.966 | 0.890 · 0.961 |
| **six-head small ResNet, AdamW, UPGrad** | 0.872 [0.860, 0.883] | 0.959 [0.953, 0.965] | 0.980 [0.977, 0.983] | 0.455 · 0.602 | 0.965 · 0.997 | 0.985 · 0.999 | 0.975 · 0.998 | 0.980 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.594 [0.583, 0.606] | 0.474 [0.452, 0.502] | 0.655 [0.640, 0.668] | 0.506 · 0.553 | 0.701 · 0.587 | 0.509 · 0.434 | 0.554 · 0.282 | 0.690 · 0.420 |
| **six-head small ResNet, AdamW, MGDA** | 0.554 [0.535, 0.574] | 0.421 [0.402, 0.450] | 0.610 [0.592, 0.627] | 0.505 · 0.381 | 0.666 · 0.693 | 0.476 · 0.432 | 0.550 · 0.280 | 0.663 · 0.438 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.630 [0.621, 0.639] | 0.479 [0.464, 0.499] | 0.648 [0.637, 0.658] | 0.657 · 0.533 | 0.670 · 0.609 | 0.500 · 0.505 | 0.515 · 0.250 | 0.716 · 0.439 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.620 [0.606, 0.634] | 0.490 [0.468, 0.521] | 0.665 [0.653, 0.677] | 0.631 · 0.525 | 0.701 · 0.635 | 0.500 · 0.651 | 0.552 · 0.210 | 0.589 · 0.421 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.600 [0.583, 0.617] | 0.472 [0.448, 0.503] | 0.661 [0.644, 0.677] | 0.543 · 0.469 | 0.682 · 0.589 | 0.500 · 0.532 | 0.526 · 0.202 | 0.553 · 0.384 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.615 [0.602, 0.628] | 0.517 [0.498, 0.541] | 0.690 [0.677, 0.703] | 0.635 · 0.577 | 0.701 · 0.625 | 0.509 · 0.533 | 0.523 · 0.179 | 0.704 · 0.377 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.630 [0.611, 0.647] | 0.482 [0.461, 0.512] | 0.674 [0.657, 0.692] | 0.528 · 0.506 | 0.674 · 0.614 | 0.629 · 0.541 | 0.508 · 0.203 | 0.696 · 0.399 |
| **six-head small ResNet, AdamW, UPGrad** | 0.587 [0.566, 0.607] | 0.474 [0.449, 0.504] | 0.637 [0.616, 0.654] | 0.558 · 0.560 | 0.684 · 0.635 | 0.563 · 0.475 | 0.533 · 0.225 | 0.607 · 0.435 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.496 · 0.431 | 0.455 · 0.533 | 0.541 · 0.101 |
| **six-head small ResNet, AdamW, MGDA** | 0.493 · 0.514 | 0.402 · 0.470 | 0.531 · 0.134 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.614 · 0.509 | 0.431 · 0.544 | 0.488 · 0.128 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.589 · 0.521 | 0.458 · 0.521 | 0.509 · 0.115 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.572 · 0.512 | 0.511 · 0.523 | 0.492 · 0.111 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.502 · 0.512 | 0.477 · 0.566 | 0.480 · 0.115 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.578 · 0.485 | 0.467 · 0.534 | 0.501 · 0.114 |
| **six-head small ResNet, AdamW, UPGrad** | 0.517 · 0.485 | 0.436 · 0.536 | 0.507 · 0.137 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.658 [0.645, 0.670] | 0.401 [0.382, 0.428] | 0.705 [0.690, 0.718] | 0.664 · 0.547 | 0.791 · 0.576 | 0.446 · 0.278 | 0.642 · 0.270 | 0.743 · 0.404 |
| **six-head small ResNet, AdamW, MGDA** | 0.607 [0.587, 0.625] | 0.359 [0.341, 0.386] | 0.674 [0.656, 0.692] | 0.560 · 0.335 | 0.760 · 0.689 | 0.505 · 0.429 | 0.593 · 0.168 | 0.703 · 0.418 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.651 [0.641, 0.660] | 0.387 [0.372, 0.413] | 0.672 [0.660, 0.683] | 0.612 · 0.457 | 0.777 · 0.608 | 0.420 · 0.270 | 0.559 · 0.239 | 0.796 · 0.436 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.652 [0.639, 0.664] | 0.446 [0.423, 0.479] | 0.711 [0.699, 0.722] | 0.737 · 0.506 | 0.791 · 0.630 | 0.381 · 0.278 | 0.588 · 0.209 | 0.648 · 0.415 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.616 [0.599, 0.632] | 0.388 [0.367, 0.418] | 0.698 [0.683, 0.714] | 0.523 · 0.399 | 0.767 · 0.576 | 0.450 · 0.354 | 0.539 · 0.199 | 0.627 · 0.384 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.668 [0.654, 0.680] | 0.499 [0.480, 0.525] | 0.762 [0.751, 0.771] | 0.699 · 0.567 | 0.728 · 0.606 | 0.509 · 0.529 | 0.600 · 0.178 | 0.791 · 0.377 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.655 [0.636, 0.673] | 0.430 [0.407, 0.461] | 0.709 [0.692, 0.724] | 0.600 · 0.486 | 0.748 · 0.597 | 0.652 · 0.536 | 0.563 · 0.200 | 0.618 · 0.212 |
| **six-head small ResNet, AdamW, UPGrad** | 0.662 [0.643, 0.680] | 0.400 [0.379, 0.429] | 0.712 [0.696, 0.728] | 0.701 · 0.554 | 0.688 · 0.424 | 0.573 · 0.400 | 0.627 · 0.219 | 0.719 · 0.435 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.496 · 0.431 | 0.428 · 0.008 | 0.455 · 0.533 | 0.541 · 0.101 |
| **six-head small ResNet, AdamW, MGDA** | 0.493 · 0.514 | 0.410 · 0.004 | 0.402 · 0.470 | 0.531 · 0.134 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.614 · 0.509 | 0.865 · 0.019 | 0.431 · 0.544 | 0.488 · 0.128 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.589 · 0.521 | 0.922 · 0.038 | 0.458 · 0.521 | 0.509 · 0.115 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.572 · 0.512 | 0.376 · 0.008 | 0.511 · 0.523 | 0.492 · 0.111 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.502 · 0.512 | 0.442 · 0.005 | 0.477 · 0.566 | 0.480 · 0.115 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.578 · 0.485 | 0.347 · 0.006 | 0.467 · 0.534 | 0.501 · 0.114 |
| **six-head small ResNet, AdamW, UPGrad** | 0.517 · 0.485 | 0.430 · 0.009 | 0.436 · 0.536 | 0.507 · 0.137 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.682 [0.671, 0.693] | 0.834 [0.827, 0.842] | 0.741 [0.730, 0.751] | 0.677 · 0.862 | 0.691 · 0.882 | 0.690 · 0.837 | 0.662 · 0.775 | 0.712 · 0.881 |
| **six-head small ResNet, AdamW, MGDA** | 0.672 [0.656, 0.686] | 0.832 [0.820, 0.845] | 0.741 [0.728, 0.755] | 0.670 · 0.847 | 0.601 · 0.855 | 0.722 · 0.890 | 0.685 · 0.794 | 0.696 · 0.853 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.672 [0.659, 0.684] | 0.829 [0.819, 0.839] | 0.739 [0.727, 0.750] | 0.621 · 0.788 | 0.692 · 0.851 | 0.682 · 0.898 | 0.652 · 0.769 | 0.684 · 0.839 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.682 [0.667, 0.698] | 0.848 [0.841, 0.857] | 0.754 [0.744, 0.764] | 0.632 · 0.847 | 0.672 · 0.859 | 0.770 · 0.910 | 0.667 · 0.795 | 0.667 · 0.854 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.681 [0.667, 0.694] | 0.839 [0.827, 0.850] | 0.748 [0.734, 0.763] | 0.673 · 0.850 | 0.683 · 0.870 | 0.749 · 0.911 | 0.669 · 0.773 | 0.669 · 0.849 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.663 [0.647, 0.679] | 0.826 [0.816, 0.837] | 0.730 [0.718, 0.742] | 0.640 · 0.851 | 0.682 · 0.849 | 0.674 · 0.907 | 0.629 · 0.761 | 0.666 · 0.850 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.600 [0.588, 0.614] | 0.809 [0.801, 0.818] | 0.698 [0.688, 0.709] | 0.405 · 0.762 | 0.638 · 0.860 | 0.678 · 0.874 | 0.592 · 0.764 | 0.686 · 0.849 |
| **six-head small ResNet, AdamW, UPGrad** | 0.670 [0.654, 0.684] | 0.830 [0.820, 0.842] | 0.734 [0.722, 0.747] | 0.669 · 0.820 | 0.666 · 0.859 | 0.741 · 0.901 | 0.658 · 0.778 | 0.662 · 0.864 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.484 · 0.514 | 0.498 · 0.930 | 0.511 · 0.370 | 0.460 · 0.687 |
| **six-head small ResNet, AdamW, MGDA** | 0.481 · 0.511 | 0.492 · 0.954 | 0.527 · 0.432 | 0.540 · 0.716 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.515 · 0.549 | 0.488 · 0.951 | 0.519 · 0.399 | 0.482 · 0.690 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.496 · 0.545 | 0.494 · 0.963 | 0.524 · 0.402 | 0.512 · 0.690 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.482 · 0.528 | 0.584 · 0.965 | 0.511 · 0.438 | 0.514 · 0.725 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.532 · 0.547 | 0.516 · 0.944 | 0.490 · 0.316 | 0.471 · 0.708 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.459 · 0.528 | 0.561 · 0.955 | 0.571 · 0.450 | 0.448 · 0.682 |
| **six-head small ResNet, AdamW, UPGrad** | 0.480 · 0.541 | 0.582 · 0.952 | 0.472 · 0.311 | 0.506 · 0.705 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.575 [0.562, 0.589] | 0.624 [0.602, 0.651] | 0.615 [0.599, 0.632] | 0.597 · 0.716 | 0.585 · 0.684 | 0.535 · 0.696 | 0.555 · 0.543 | 0.640 · 0.642 |
| **six-head small ResNet, AdamW, MGDA** | 0.601 [0.583, 0.619] | 0.630 [0.608, 0.657] | 0.628 [0.608, 0.646] | 0.600 · 0.728 | 0.575 · 0.589 | 0.641 · 0.708 | 0.559 · 0.583 | 0.662 · 0.593 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.578 [0.563, 0.593] | 0.631 [0.614, 0.653] | 0.634 [0.618, 0.649] | 0.587 · 0.711 | 0.596 · 0.669 | 0.523 · 0.729 | 0.508 · 0.521 | 0.643 · 0.567 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.611 [0.592, 0.631] | 0.642 [0.626, 0.663] | 0.644 [0.630, 0.658] | 0.593 · 0.702 | 0.579 · 0.635 | 0.695 · 0.757 | 0.562 · 0.539 | 0.623 · 0.582 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.591 [0.574, 0.607] | 0.640 [0.616, 0.668] | 0.647 [0.628, 0.666] | 0.595 · 0.734 | 0.571 · 0.656 | 0.654 · 0.780 | 0.558 · 0.569 | 0.629 · 0.590 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.574 [0.557, 0.590] | 0.629 [0.607, 0.653] | 0.616 [0.600, 0.631] | 0.604 · 0.722 | 0.592 · 0.681 | 0.505 · 0.779 | 0.531 · 0.563 | 0.605 · 0.534 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.526 [0.511, 0.542] | 0.594 [0.575, 0.615] | 0.589 [0.576, 0.602] | 0.378 · 0.614 | 0.596 · 0.651 | 0.517 · 0.777 | 0.490 · 0.514 | 0.651 · 0.657 |
| **six-head small ResNet, AdamW, UPGrad** | 0.580 [0.562, 0.597] | 0.632 [0.611, 0.657] | 0.624 [0.608, 0.640] | 0.579 · 0.727 | 0.580 · 0.663 | 0.641 · 0.737 | 0.555 · 0.545 | 0.605 · 0.586 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.484 · 0.514 | 0.511 · 0.370 | 0.460 · 0.687 |
| **six-head small ResNet, AdamW, MGDA** | 0.481 · 0.511 | 0.527 · 0.432 | 0.540 · 0.716 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.515 · 0.549 | 0.519 · 0.399 | 0.482 · 0.690 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.496 · 0.545 | 0.524 · 0.402 | 0.512 · 0.690 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.482 · 0.528 | 0.511 · 0.438 | 0.514 · 0.725 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.532 · 0.547 | 0.490 · 0.316 | 0.471 · 0.708 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.459 · 0.528 | 0.571 · 0.450 | 0.448 · 0.682 |
| **six-head small ResNet, AdamW, UPGrad** | 0.480 · 0.541 | 0.472 · 0.311 | 0.506 · 0.705 |
