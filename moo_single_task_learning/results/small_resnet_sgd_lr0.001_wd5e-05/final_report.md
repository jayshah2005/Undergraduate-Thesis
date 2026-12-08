# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.001_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.900 [0.887, 0.913] | 0.961 [0.951, 0.969] | 0.981 [0.977, 0.985] | 0.610 · 0.686 | 0.975 · 0.991 | 1.000 · 1.000 | 0.975 · 0.980 | 0.940 · 1.000 |
| **six-head small ResNet, SGD, MGDA** | 0.863 [0.847, 0.878] | 0.921 [0.907, 0.932] | 0.966 [0.960, 0.971] | 0.585 · 0.615 | 0.920 · 0.988 | 0.990 · 1.000 | 0.935 · 0.951 | 0.885 · 0.951 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.864 [0.848, 0.878] | 0.938 [0.928, 0.947] | 0.972 [0.967, 0.977] | 0.575 · 0.628 | 0.955 · 0.997 | 0.970 · 0.993 | 0.930 · 0.980 | 0.890 · 0.996 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.880 [0.868, 0.892] | 0.943 [0.935, 0.950] | 0.973 [0.969, 0.977] | 0.540 · 0.565 | 0.940 · 0.995 | 1.000 · 1.000 | 0.980 · 0.978 | 0.940 · 0.992 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.892 [0.879, 0.904] | 0.953 [0.946, 0.960] | 0.980 [0.977, 0.982] | 0.595 · 0.623 | 0.985 · 0.999 | 0.985 · 0.999 | 0.950 · 0.986 | 0.945 · 0.994 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.886 [0.872, 0.898] | 0.935 [0.925, 0.945] | 0.972 [0.968, 0.977] | 0.580 · 0.630 | 0.940 · 0.994 | 0.975 · 0.986 | 0.960 · 0.986 | 0.975 · 0.995 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.879 [0.865, 0.892] | 0.936 [0.926, 0.946] | 0.973 [0.969, 0.978] | 0.575 · 0.626 | 0.965 · 0.994 | 0.985 · 0.990 | 0.900 · 0.944 | 0.970 · 0.998 |
| **six-head small ResNet, SGD, UPGrad** | 0.873 [0.860, 0.885] | 0.956 [0.952, 0.960] | 0.979 [0.976, 0.981] | 0.495 · 0.583 | 0.985 · 0.996 | 0.990 · 1.000 | 0.980 · 0.998 | 0.915 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.643 [0.621, 0.664] | 0.513 [0.486, 0.545] | 0.701 [0.686, 0.715] | 0.659 · 0.579 | 0.701 · 0.555 | 0.582 · 0.539 | 0.544 · 0.233 | 0.684 · 0.443 |
| **six-head small ResNet, SGD, MGDA** | 0.571 [0.550, 0.592] | 0.435 [0.411, 0.467] | 0.629 [0.611, 0.648] | 0.438 · 0.328 | 0.699 · 0.603 | 0.571 · 0.518 | 0.538 · 0.254 | 0.669 · 0.432 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.589 [0.567, 0.610] | 0.409 [0.388, 0.442] | 0.601 [0.581, 0.621] | 0.446 · 0.350 | 0.705 · 0.611 | 0.558 · 0.472 | 0.514 · 0.209 | 0.711 · 0.468 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.621 [0.607, 0.636] | 0.499 [0.475, 0.531] | 0.672 [0.658, 0.688] | 0.684 · 0.565 | 0.701 · 0.642 | 0.523 · 0.463 | 0.511 · 0.240 | 0.687 · 0.466 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.604 [0.582, 0.625] | 0.431 [0.409, 0.463] | 0.631 [0.611, 0.651] | 0.460 · 0.344 | 0.719 · 0.571 | 0.576 · 0.486 | 0.477 · 0.210 | 0.705 · 0.462 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.603 [0.581, 0.622] | 0.402 [0.381, 0.438] | 0.608 [0.588, 0.628] | 0.487 · 0.350 | 0.707 · 0.556 | 0.571 · 0.484 | 0.536 · 0.197 | 0.693 · 0.472 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.579 [0.557, 0.601] | 0.380 [0.363, 0.409] | 0.585 [0.566, 0.606] | 0.446 · 0.348 | 0.678 · 0.607 | 0.549 · 0.466 | 0.537 · 0.189 | 0.693 · 0.466 |
| **six-head small ResNet, SGD, UPGrad** | 0.611 [0.599, 0.623] | 0.469 [0.450, 0.496] | 0.662 [0.650, 0.674] | 0.536 · 0.579 | 0.709 · 0.617 | 0.503 · 0.554 | 0.559 · 0.217 | 0.723 · 0.461 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.494 · 0.499 | 0.511 · 0.563 | 0.540 · 0.137 |
| **six-head small ResNet, SGD, MGDA** | 0.408 · 0.359 | 0.504 · 0.505 | 0.495 · 0.103 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.469 · 0.417 | 0.474 · 0.458 | 0.504 · 0.116 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.514 · 0.529 | 0.455 · 0.547 | 0.504 · 0.134 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.494 · 0.453 | 0.490 · 0.476 | 0.534 · 0.122 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.487 · 0.433 | 0.482 · 0.440 | 0.513 · 0.127 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.442 · 0.384 | 0.474 · 0.426 | 0.504 · 0.121 |
| **six-head small ResNet, SGD, UPGrad** | 0.516 · 0.442 | 0.485 · 0.508 | 0.539 · 0.143 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.717 [0.698, 0.736] | 0.493 [0.469, 0.528] | 0.781 [0.769, 0.792] | 0.755 · 0.535 | 0.791 · 0.543 | 0.619 · 0.533 | 0.614 · 0.229 | 0.767 · 0.443 |
| **six-head small ResNet, SGD, MGDA** | 0.634 [0.615, 0.654] | 0.422 [0.398, 0.454] | 0.721 [0.707, 0.734] | 0.465 · 0.276 | 0.787 · 0.590 | 0.620 · 0.505 | 0.605 · 0.247 | 0.746 · 0.428 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.653 [0.634, 0.672] | 0.386 [0.365, 0.420] | 0.684 [0.669, 0.700] | 0.478 · 0.287 | 0.790 · 0.597 | 0.586 · 0.415 | 0.603 · 0.203 | 0.793 · 0.464 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.683 [0.670, 0.698] | 0.476 [0.452, 0.509] | 0.742 [0.728, 0.754] | 0.769 · 0.553 | 0.791 · 0.632 | 0.530 · 0.458 | 0.591 · 0.235 | 0.735 · 0.432 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.661 [0.641, 0.681] | 0.406 [0.383, 0.438] | 0.702 [0.687, 0.718] | 0.488 · 0.281 | 0.802 · 0.559 | 0.613 · 0.437 | 0.546 · 0.199 | 0.778 · 0.457 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.668 [0.650, 0.687] | 0.381 [0.359, 0.415] | 0.693 [0.677, 0.709] | 0.537 · 0.292 | 0.795 · 0.543 | 0.592 · 0.414 | 0.624 · 0.194 | 0.773 · 0.468 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.645 [0.625, 0.665] | 0.358 [0.342, 0.389] | 0.677 [0.662, 0.692] | 0.478 · 0.286 | 0.767 · 0.595 | 0.581 · 0.409 | 0.630 · 0.186 | 0.773 · 0.462 |
| **six-head small ResNet, SGD, UPGrad** | 0.678 [0.666, 0.688] | 0.443 [0.423, 0.472] | 0.734 [0.723, 0.745] | 0.630 · 0.515 | 0.799 · 0.610 | 0.505 · 0.550 | 0.635 · 0.204 | 0.804 · 0.458 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.494 · 0.499 | 0.494 · 0.005 | 0.511 · 0.563 | 0.540 · 0.137 |
| **six-head small ResNet, SGD, MGDA** | 0.408 · 0.359 | 0.498 · 0.008 | 0.504 · 0.505 | 0.495 · 0.103 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.469 · 0.417 | 0.418 · 0.011 | 0.474 · 0.458 | 0.504 · 0.116 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.514 · 0.529 | 0.466 · 0.006 | 0.455 · 0.547 | 0.504 · 0.134 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.494 · 0.453 | 0.418 · 0.011 | 0.490 · 0.476 | 0.534 · 0.122 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.487 · 0.433 | 0.426 · 0.013 | 0.482 · 0.440 | 0.513 · 0.127 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.442 · 0.384 | 0.420 · 0.012 | 0.474 · 0.426 | 0.504 · 0.121 |
| **six-head small ResNet, SGD, UPGrad** | 0.516 · 0.442 | 0.462 · 0.004 | 0.485 · 0.508 | 0.539 · 0.143 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.697 [0.687, 0.708] | 0.851 [0.845, 0.858] | 0.765 [0.756, 0.773] | 0.659 · 0.841 | 0.692 · 0.878 | 0.768 · 0.916 | 0.671 · 0.774 | 0.716 · 0.881 |
| **six-head small ResNet, SGD, MGDA** | 0.678 [0.662, 0.694] | 0.835 [0.825, 0.846] | 0.745 [0.731, 0.759] | 0.591 · 0.839 | 0.687 · 0.843 | 0.765 · 0.905 | 0.662 · 0.784 | 0.639 · 0.796 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.652 [0.638, 0.667] | 0.831 [0.822, 0.840] | 0.735 [0.724, 0.746] | 0.622 · 0.856 | 0.684 · 0.848 | 0.766 · 0.908 | 0.671 · 0.784 | 0.567 · 0.821 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.657 [0.642, 0.672] | 0.836 [0.828, 0.846] | 0.743 [0.732, 0.755] | 0.619 · 0.795 | 0.672 · 0.843 | 0.640 · 0.872 | 0.662 · 0.773 | 0.691 · 0.876 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.692 [0.676, 0.707] | 0.846 [0.838, 0.856] | 0.761 [0.749, 0.772] | 0.630 · 0.852 | 0.710 · 0.871 | 0.739 · 0.906 | 0.648 · 0.785 | 0.722 · 0.861 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.678 [0.664, 0.693] | 0.849 [0.841, 0.858] | 0.755 [0.744, 0.766] | 0.652 · 0.859 | 0.684 · 0.857 | 0.746 · 0.898 | 0.671 · 0.795 | 0.662 · 0.869 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.654 [0.639, 0.669] | 0.831 [0.821, 0.841] | 0.733 [0.722, 0.744] | 0.639 · 0.856 | 0.687 · 0.846 | 0.774 · 0.907 | 0.660 · 0.792 | 0.565 · 0.825 |
| **six-head small ResNet, SGD, UPGrad** | 0.693 [0.678, 0.707] | 0.847 [0.840, 0.856] | 0.757 [0.746, 0.767] | 0.674 · 0.857 | 0.685 · 0.867 | 0.739 · 0.899 | 0.677 · 0.783 | 0.704 · 0.869 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.488 · 0.538 | 0.496 · 0.951 | 0.517 · 0.407 | 0.511 · 0.708 |
| **six-head small ResNet, SGD, MGDA** | 0.515 · 0.534 | 0.568 · 0.956 | 0.558 · 0.471 | 0.510 · 0.725 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.461 · 0.538 | 0.492 · 0.955 | 0.479 · 0.362 | 0.512 · 0.699 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.491 · 0.523 | 0.537 · 0.959 | 0.501 · 0.405 | 0.463 · 0.695 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.505 · 0.583 | 0.597 · 0.948 | 0.522 · 0.426 | 0.486 · 0.714 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.485 · 0.556 | 0.483 · 0.973 | 0.525 · 0.453 | 0.494 · 0.693 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.487 · 0.537 | 0.541 · 0.962 | 0.476 · 0.360 | 0.509 · 0.708 |
| **six-head small ResNet, SGD, UPGrad** | 0.487 · 0.573 | 0.547 · 0.947 | 0.499 · 0.339 | 0.516 · 0.707 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.609 [0.597, 0.622] | 0.655 [0.641, 0.674] | 0.655 [0.642, 0.668] | 0.579 · 0.711 | 0.590 · 0.660 | 0.685 · 0.773 | 0.568 · 0.544 | 0.659 · 0.634 |
| **six-head small ResNet, SGD, MGDA** | 0.612 [0.593, 0.630] | 0.659 [0.637, 0.684] | 0.654 [0.637, 0.671] | 0.534 · 0.700 | 0.584 · 0.634 | 0.728 · 0.779 | 0.555 · 0.542 | 0.608 · 0.634 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.573 [0.557, 0.589] | 0.634 [0.614, 0.659] | 0.626 [0.612, 0.640] | 0.558 · 0.732 | 0.578 · 0.626 | 0.689 · 0.784 | 0.562 · 0.556 | 0.543 · 0.579 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.577 [0.558, 0.596] | 0.635 [0.618, 0.656] | 0.633 [0.617, 0.648] | 0.552 · 0.700 | 0.602 · 0.637 | 0.553 · 0.656 | 0.555 · 0.533 | 0.625 · 0.646 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.602 [0.585, 0.619] | 0.659 [0.637, 0.686] | 0.656 [0.640, 0.672] | 0.571 · 0.732 | 0.616 · 0.665 | 0.645 · 0.781 | 0.535 · 0.586 | 0.620 · 0.585 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.596 [0.578, 0.614] | 0.649 [0.630, 0.673] | 0.651 [0.637, 0.667] | 0.584 · 0.733 | 0.578 · 0.630 | 0.696 · 0.761 | 0.562 · 0.545 | 0.591 · 0.650 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.580 [0.562, 0.597] | 0.638 [0.619, 0.663] | 0.627 [0.613, 0.641] | 0.577 · 0.732 | 0.578 · 0.633 | 0.719 · 0.785 | 0.556 · 0.595 | 0.544 · 0.572 |
| **six-head small ResNet, SGD, UPGrad** | 0.589 [0.573, 0.606] | 0.651 [0.631, 0.674] | 0.642 [0.627, 0.658] | 0.592 · 0.743 | 0.574 · 0.649 | 0.626 · 0.772 | 0.560 · 0.529 | 0.613 · 0.601 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.488 · 0.538 | 0.517 · 0.407 | 0.511 · 0.708 |
| **six-head small ResNet, SGD, MGDA** | 0.515 · 0.534 | 0.558 · 0.471 | 0.510 · 0.725 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.461 · 0.538 | 0.479 · 0.362 | 0.512 · 0.699 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.491 · 0.523 | 0.501 · 0.405 | 0.463 · 0.695 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.505 · 0.583 | 0.522 · 0.426 | 0.486 · 0.714 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.485 · 0.556 | 0.525 · 0.453 | 0.494 · 0.693 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.487 · 0.537 | 0.476 · 0.360 | 0.509 · 0.708 |
| **six-head small ResNet, SGD, UPGrad** | 0.487 · 0.573 | 0.499 · 0.339 | 0.516 · 0.707 |
