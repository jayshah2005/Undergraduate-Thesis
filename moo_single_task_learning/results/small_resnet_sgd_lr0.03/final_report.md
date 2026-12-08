# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.03`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.904 [0.889, 0.918] | 0.954 [0.944, 0.964] | 0.981 [0.977, 0.985] | 0.735 · 0.797 | 0.955 · 0.973 | 0.990 · 0.997 | 0.920 · 0.926 | 0.920 · 0.972 |
| **six-head small ResNet, SGD, MGDA** | 0.856 [0.840, 0.872] | 0.916 [0.903, 0.928] | 0.952 [0.945, 0.958] | 0.620 · 0.711 | 0.950 · 0.972 | 0.965 · 0.988 | 0.835 · 0.870 | 0.910 · 0.991 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.865 [0.850, 0.879] | 0.929 [0.918, 0.939] | 0.968 [0.963, 0.972] | 0.600 · 0.608 | 0.980 · 1.000 | 0.980 · 0.991 | 0.910 · 0.951 | 0.855 · 0.972 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.874 [0.859, 0.888] | 0.938 [0.924, 0.951] | 0.971 [0.965, 0.977] | 0.635 · 0.689 | 0.920 · 0.961 | 0.975 · 0.997 | 0.945 · 0.976 | 0.895 · 0.967 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.875 [0.859, 0.890] | 0.936 [0.925, 0.946] | 0.967 [0.961, 0.972] | 0.595 · 0.682 | 0.980 · 0.995 | 0.990 · 1.000 | 0.880 · 0.943 | 0.930 · 0.994 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.860 [0.845, 0.875] | 0.837 [0.827, 0.847] | 0.923 [0.917, 0.928] | 0.700 · 0.597 | 0.890 · 0.947 | 0.995 · 1.000 | 0.840 · 0.944 | 0.875 · 0.959 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.830 [0.817, 0.842] | 0.899 [0.887, 0.909] | 0.948 [0.941, 0.953] | 0.500 · 0.477 | 0.965 · 0.985 | 0.995 · 1.000 | 0.835 · 0.968 | 0.855 · 0.967 |
| **six-head small ResNet, SGD, UPGrad** | 0.908 [0.896, 0.920] | 0.959 [0.952, 0.965] | 0.978 [0.975, 0.981] | 0.645 · 0.670 | 0.985 · 0.993 | 0.985 · 0.998 | 0.985 · 0.992 | 0.940 · 0.998 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.629 [0.609, 0.648] | 0.490 [0.469, 0.522] | 0.700 [0.683, 0.716] | 0.666 · 0.566 | 0.693 · 0.513 | 0.572 · 0.584 | 0.552 · 0.265 | 0.667 · 0.419 |
| **six-head small ResNet, SGD, MGDA** | 0.638 [0.623, 0.652] | 0.487 [0.469, 0.514] | 0.696 [0.682, 0.709] | 0.676 · 0.587 | 0.707 · 0.617 | 0.489 · 0.382 | 0.554 · 0.247 | 0.655 · 0.426 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.653 [0.635, 0.669] | 0.497 [0.471, 0.533] | 0.680 [0.663, 0.697] | 0.654 · 0.544 | 0.707 · 0.600 | 0.530 · 0.433 | 0.500 · 0.187 | 0.608 · 0.427 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.626 [0.615, 0.636] | 0.478 [0.459, 0.505] | 0.682 [0.670, 0.693] | 0.629 · 0.548 | 0.701 · 0.533 | 0.500 · 0.594 | 0.501 · 0.290 | 0.699 · 0.394 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.657 [0.639, 0.675] | 0.514 [0.488, 0.551] | 0.716 [0.702, 0.730] | 0.681 · 0.565 | 0.695 · 0.641 | 0.552 · 0.570 | 0.564 · 0.239 | 0.690 · 0.429 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.624 [0.609, 0.638] | 0.501 [0.477, 0.528] | 0.666 [0.651, 0.680] | 0.651 · 0.607 | 0.693 · 0.624 | 0.500 · 0.519 | 0.511 · 0.219 | 0.691 · 0.382 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.626 [0.610, 0.642] | 0.498 [0.472, 0.528] | 0.680 [0.665, 0.694] | 0.679 · 0.560 | 0.709 · 0.653 | 0.516 · 0.509 | 0.474 · 0.225 | 0.675 · 0.438 |
| **six-head small ResNet, SGD, UPGrad** | 0.616 [0.600, 0.631] | 0.488 [0.468, 0.514] | 0.675 [0.661, 0.689] | 0.674 · 0.579 | 0.686 · 0.588 | 0.530 · 0.506 | 0.537 · 0.268 | 0.679 · 0.419 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.507 · 0.482 | 0.468 · 0.506 | 0.493 · 0.187 |
| **six-head small ResNet, SGD, MGDA** | 0.600 · 0.535 | 0.473 · 0.497 | 0.493 · 0.108 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.620 · 0.452 | 0.564 · 0.535 | 0.544 · 0.154 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.505 · 0.423 | 0.538 · 0.540 | 0.541 · 0.148 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.595 · 0.500 | 0.489 · 0.587 | 0.496 · 0.115 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.600 · 0.481 | 0.426 · 0.576 | 0.521 · 0.128 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.511 · 0.511 | 0.504 · 0.543 | 0.493 · 0.106 |
| **six-head small ResNet, SGD, UPGrad** | 0.492 · 0.461 | 0.428 · 0.526 | 0.513 · 0.122 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.681 [0.662, 0.701] | 0.460 [0.437, 0.493] | 0.756 [0.741, 0.770] | 0.748 · 0.560 | 0.779 · 0.510 | 0.594 · 0.573 | 0.636 · 0.256 | 0.654 · 0.356 |
| **six-head small ResNet, SGD, MGDA** | 0.690 [0.676, 0.703] | 0.481 [0.463, 0.509] | 0.782 [0.771, 0.793] | 0.761 · 0.578 | 0.795 · 0.613 | 0.493 · 0.380 | 0.585 · 0.242 | 0.729 · 0.426 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.694 [0.678, 0.708] | 0.469 [0.443, 0.504] | 0.726 [0.710, 0.741] | 0.745 · 0.529 | 0.791 · 0.585 | 0.573 · 0.429 | 0.500 · 0.172 | 0.635 · 0.401 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.683 [0.673, 0.693] | 0.460 [0.443, 0.486] | 0.757 [0.747, 0.765] | 0.709 · 0.535 | 0.791 · 0.530 | 0.500 · 0.589 | 0.547 · 0.289 | 0.785 · 0.392 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.650 [0.632, 0.667] | 0.340 [0.327, 0.359] | 0.683 [0.666, 0.700] | 0.733 · 0.526 | 0.629 · 0.358 | 0.542 · 0.371 | 0.597 · 0.233 | 0.650 · 0.244 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.685 [0.671, 0.698] | 0.492 [0.468, 0.518] | 0.755 [0.743, 0.765] | 0.749 · 0.603 | 0.783 · 0.609 | 0.500 · 0.516 | 0.559 · 0.211 | 0.768 · 0.382 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.682 [0.667, 0.697] | 0.478 [0.453, 0.510] | 0.746 [0.731, 0.759] | 0.749 · 0.536 | 0.795 · 0.640 | 0.528 · 0.487 | 0.533 · 0.221 | 0.735 · 0.424 |
| **six-head small ResNet, SGD, UPGrad** | 0.672 [0.657, 0.688] | 0.438 [0.416, 0.463] | 0.727 [0.714, 0.738] | 0.769 · 0.571 | 0.775 · 0.575 | 0.549 · 0.502 | 0.627 · 0.262 | 0.668 · 0.290 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.507 · 0.482 | 0.440 · 0.006 | 0.468 · 0.506 | 0.493 · 0.187 |
| **six-head small ResNet, SGD, MGDA** | 0.600 · 0.535 | 0.496 · 0.005 | 0.473 · 0.497 | 0.493 · 0.108 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.620 · 0.452 | 0.496 · 0.005 | 0.564 · 0.535 | 0.544 · 0.154 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.505 · 0.423 | 0.474 · 0.004 | 0.538 · 0.540 | 0.541 · 0.148 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.595 · 0.500 | 0.289 · 0.005 | 0.489 · 0.587 | 0.496 · 0.115 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.600 · 0.481 | 0.500 · 0.008 | 0.426 · 0.576 | 0.521 · 0.128 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.511 · 0.511 | 0.476 · 0.005 | 0.504 · 0.543 | 0.493 · 0.106 |
| **six-head small ResNet, SGD, UPGrad** | 0.492 · 0.461 | 0.436 · 0.004 | 0.428 · 0.526 | 0.513 · 0.122 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.675 [0.658, 0.691] | 0.847 [0.838, 0.856] | 0.754 [0.742, 0.766] | 0.598 · 0.854 | 0.709 · 0.864 | 0.770 · 0.915 | 0.642 · 0.773 | 0.645 · 0.849 |
| **six-head small ResNet, SGD, MGDA** | 0.661 [0.644, 0.677] | 0.822 [0.811, 0.832] | 0.710 [0.697, 0.722] | 0.650 · 0.843 | 0.681 · 0.860 | 0.729 · 0.909 | 0.679 · 0.773 | 0.604 · 0.821 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.680 [0.665, 0.695] | 0.838 [0.829, 0.848] | 0.731 [0.720, 0.743] | 0.602 · 0.797 | 0.690 · 0.859 | 0.656 · 0.850 | 0.690 · 0.813 | 0.722 · 0.874 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.634 [0.618, 0.651] | 0.826 [0.817, 0.835] | 0.715 [0.702, 0.726] | 0.653 · 0.864 | 0.663 · 0.864 | 0.685 · 0.911 | 0.644 · 0.777 | 0.567 · 0.797 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.668 [0.653, 0.683] | 0.828 [0.816, 0.840] | 0.737 [0.724, 0.749] | 0.663 · 0.851 | 0.634 · 0.841 | 0.757 · 0.897 | 0.648 · 0.772 | 0.667 · 0.814 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.649 [0.634, 0.664] | 0.822 [0.811, 0.834] | 0.727 [0.712, 0.741] | 0.680 · 0.807 | 0.625 · 0.822 | 0.701 · 0.888 | 0.671 · 0.787 | 0.630 · 0.862 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.691 [0.679, 0.704] | 0.845 [0.835, 0.854] | 0.747 [0.738, 0.757] | 0.648 · 0.826 | 0.635 · 0.859 | 0.769 · 0.896 | 0.665 · 0.796 | 0.717 · 0.852 |
| **six-head small ResNet, SGD, UPGrad** | 0.703 [0.691, 0.715] | 0.855 [0.848, 0.863] | 0.762 [0.751, 0.772] | 0.665 · 0.842 | 0.684 · 0.879 | 0.770 · 0.895 | 0.660 · 0.785 | 0.739 · 0.883 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.475 · 0.544 | 0.543 · 0.960 | 0.540 · 0.419 | 0.548 · 0.732 |
| **six-head small ResNet, SGD, MGDA** | 0.499 · 0.531 | 0.527 · 0.965 | 0.459 · 0.325 | 0.521 · 0.688 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.523 · 0.609 | 0.535 · 0.979 | 0.496 · 0.338 | 0.508 · 0.693 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.489 · 0.535 | 0.524 · 0.963 | 0.484 · 0.375 | 0.489 · 0.704 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.462 · 0.527 | 0.592 · 0.958 | 0.518 · 0.415 | 0.505 · 0.689 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.471 · 0.515 | 0.494 · 0.948 | 0.494 · 0.386 | 0.473 · 0.664 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.529 | 0.490 · 0.958 | 0.512 · 0.382 | 0.555 · 0.740 |
| **six-head small ResNet, SGD, UPGrad** | 0.485 · 0.537 | 0.496 · 0.962 | 0.513 · 0.424 | 0.532 · 0.707 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.591 [0.571, 0.610] | 0.646 [0.623, 0.676] | 0.645 [0.629, 0.661] | 0.549 · 0.672 | 0.596 · 0.651 | 0.695 · 0.800 | 0.498 · 0.518 | 0.605 · 0.648 |
| **six-head small ResNet, SGD, MGDA** | 0.557 [0.539, 0.577] | 0.592 [0.573, 0.618] | 0.587 [0.571, 0.604] | 0.583 · 0.711 | 0.577 · 0.605 | 0.598 · 0.772 | 0.566 · 0.550 | 0.510 · 0.468 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.574 [0.557, 0.591] | 0.630 [0.612, 0.649] | 0.613 [0.598, 0.628] | 0.565 · 0.707 | 0.590 · 0.649 | 0.484 · 0.570 | 0.543 · 0.548 | 0.632 · 0.603 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.525 [0.508, 0.546] | 0.597 [0.579, 0.620] | 0.589 [0.575, 0.605] | 0.587 · 0.714 | 0.520 · 0.637 | 0.519 · 0.773 | 0.502 · 0.548 | 0.558 · 0.576 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.585 [0.567, 0.604] | 0.627 [0.608, 0.651] | 0.627 [0.609, 0.644] | 0.592 · 0.716 | 0.574 · 0.580 | 0.666 · 0.764 | 0.505 · 0.522 | 0.639 · 0.593 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.549 [0.531, 0.568] | 0.600 [0.578, 0.628] | 0.605 [0.585, 0.626] | 0.594 · 0.717 | 0.525 · 0.524 | 0.549 · 0.768 | 0.568 · 0.553 | 0.600 · 0.568 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.599 [0.584, 0.613] | 0.655 [0.635, 0.678] | 0.632 [0.618, 0.645] | 0.571 · 0.738 | 0.579 · 0.610 | 0.690 · 0.807 | 0.514 · 0.540 | 0.614 · 0.540 |
| **six-head small ResNet, SGD, UPGrad** | 0.607 [0.593, 0.620] | 0.653 [0.634, 0.674] | 0.649 [0.633, 0.666] | 0.588 · 0.711 | 0.578 · 0.660 | 0.695 · 0.763 | 0.533 · 0.538 | 0.639 · 0.610 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.475 · 0.544 | 0.540 · 0.419 | 0.548 · 0.732 |
| **six-head small ResNet, SGD, MGDA** | 0.499 · 0.531 | 0.459 · 0.325 | 0.521 · 0.688 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.523 · 0.609 | 0.496 · 0.338 | 0.508 · 0.693 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.489 · 0.535 | 0.484 · 0.375 | 0.489 · 0.704 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.462 · 0.527 | 0.518 · 0.415 | 0.505 · 0.689 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.471 · 0.515 | 0.494 · 0.386 | 0.473 · 0.664 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.529 | 0.512 · 0.382 | 0.555 · 0.740 |
| **six-head small ResNet, SGD, UPGrad** | 0.485 · 0.537 | 0.513 · 0.424 | 0.532 · 0.707 |
