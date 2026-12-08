# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.917 [0.907, 0.927] | 0.955 [0.949, 0.961] | 0.974 [0.970, 0.978] | 0.645 · 0.696 | 0.985 · 1.000 | 1.000 · 1.000 | 0.970 · 0.983 | 0.985 · 1.000 |
| **six-head small ResNet, SGD, MGDA** | 0.861 [0.846, 0.876] | 0.918 [0.905, 0.930] | 0.966 [0.961, 0.971] | 0.555 · 0.607 | 0.935 · 0.974 | 0.980 · 0.999 | 0.910 · 0.943 | 0.925 · 0.987 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.874 [0.859, 0.888] | 0.940 [0.929, 0.949] | 0.973 [0.967, 0.978] | 0.590 · 0.658 | 0.940 · 0.997 | 0.975 · 0.999 | 0.945 · 0.971 | 0.920 · 0.995 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.895 [0.882, 0.908] | 0.936 [0.926, 0.945] | 0.970 [0.964, 0.974] | 0.610 · 0.675 | 0.950 · 0.978 | 0.985 · 1.000 | 0.965 · 0.976 | 0.965 · 0.997 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.879 [0.865, 0.893] | 0.957 [0.950, 0.963] | 0.981 [0.977, 0.984] | 0.565 · 0.647 | 0.955 · 0.997 | 0.995 · 1.000 | 0.940 · 0.981 | 0.940 · 0.998 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.870 [0.854, 0.885] | 0.922 [0.910, 0.933] | 0.961 [0.955, 0.968] | 0.595 · 0.666 | 0.950 · 0.993 | 0.965 · 0.998 | 0.955 · 0.991 | 0.885 · 0.951 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.884 [0.869, 0.898] | 0.928 [0.918, 0.938] | 0.970 [0.966, 0.974] | 0.595 · 0.655 | 0.950 · 0.996 | 0.965 · 0.997 | 0.965 · 0.990 | 0.945 · 0.987 |
| **six-head small ResNet, SGD, UPGrad** | 0.923 [0.909, 0.937] | 0.958 [0.946, 0.970] | 0.981 [0.975, 0.986] | 0.785 · 0.781 | 0.975 · 0.984 | 0.990 · 1.000 | 0.945 · 0.975 | 0.920 · 0.987 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.613 [0.597, 0.630] | 0.492 [0.468, 0.524] | 0.673 [0.660, 0.685] | 0.591 · 0.521 | 0.693 · 0.626 | 0.544 · 0.596 | 0.562 · 0.169 | 0.679 · 0.442 |
| **six-head small ResNet, SGD, MGDA** | 0.567 [0.548, 0.585] | 0.447 [0.424, 0.478] | 0.644 [0.627, 0.661] | 0.474 · 0.380 | 0.632 · 0.620 | 0.500 · 0.452 | 0.542 · 0.298 | 0.593 · 0.413 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.626 [0.607, 0.645] | 0.474 [0.450, 0.508] | 0.673 [0.654, 0.691] | 0.573 · 0.501 | 0.707 · 0.614 | 0.654 · 0.484 | 0.537 · 0.206 | 0.686 · 0.400 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.650 [0.631, 0.667] | 0.476 [0.453, 0.512] | 0.679 [0.663, 0.694] | 0.569 · 0.534 | 0.701 · 0.612 | 0.661 · 0.606 | 0.539 · 0.241 | 0.655 · 0.434 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.614 [0.590, 0.639] | 0.475 [0.447, 0.510] | 0.658 [0.639, 0.675] | 0.616 · 0.569 | 0.693 · 0.609 | 0.577 · 0.545 | 0.530 · 0.193 | 0.678 · 0.453 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.641 [0.620, 0.662] | 0.510 [0.478, 0.548] | 0.693 [0.672, 0.713] | 0.609 · 0.544 | 0.701 · 0.633 | 0.660 · 0.538 | 0.489 · 0.181 | 0.677 · 0.421 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.643 [0.623, 0.663] | 0.481 [0.459, 0.513] | 0.685 [0.666, 0.704] | 0.631 · 0.594 | 0.709 · 0.610 | 0.642 · 0.452 | 0.444 · 0.178 | 0.679 · 0.445 |
| **six-head small ResNet, SGD, UPGrad** | 0.617 [0.598, 0.636] | 0.494 [0.474, 0.519] | 0.676 [0.661, 0.690] | 0.574 · 0.531 | 0.701 · 0.653 | 0.557 · 0.501 | 0.466 · 0.253 | 0.708 · 0.411 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.494 · 0.441 | 0.472 · 0.552 | 0.526 · 0.119 |
| **six-head small ResNet, SGD, MGDA** | 0.554 · 0.522 | 0.489 · 0.536 | 0.531 · 0.125 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.452 · 0.433 | 0.491 · 0.545 | 0.537 · 0.116 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.591 · 0.482 | 0.498 · 0.523 | 0.531 · 0.146 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.474 · 0.455 | 0.454 · 0.520 | 0.549 · 0.132 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.506 · 0.469 | 0.501 · 0.587 | 0.523 · 0.129 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.494 · 0.497 | 0.506 · 0.558 | 0.551 · 0.123 |
| **six-head small ResNet, SGD, UPGrad** | 0.506 · 0.457 | 0.462 · 0.557 | 0.527 · 0.115 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.650 [0.633, 0.666] | 0.372 [0.356, 0.397] | 0.699 [0.685, 0.714] | 0.728 · 0.517 | 0.743 · 0.610 | 0.552 · 0.591 | 0.564 · 0.120 | 0.684 · 0.315 |
| **six-head small ResNet, SGD, MGDA** | 0.607 [0.589, 0.624] | 0.411 [0.389, 0.444] | 0.714 [0.697, 0.729] | 0.584 · 0.344 | 0.665 · 0.587 | 0.500 · 0.442 | 0.561 · 0.294 | 0.651 · 0.408 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.703 [0.685, 0.721] | 0.458 [0.435, 0.491] | 0.752 [0.739, 0.765] | 0.603 · 0.455 | 0.795 · 0.603 | 0.730 · 0.478 | 0.630 · 0.194 | 0.772 · 0.395 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.689 [0.671, 0.706] | 0.416 [0.394, 0.451] | 0.724 [0.711, 0.737] | 0.674 · 0.509 | 0.791 · 0.598 | 0.682 · 0.600 | 0.580 · 0.231 | 0.623 · 0.328 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.659 [0.634, 0.683] | 0.422 [0.395, 0.460] | 0.709 [0.693, 0.726] | 0.652 · 0.534 | 0.721 · 0.510 | 0.648 · 0.537 | 0.615 · 0.180 | 0.675 · 0.406 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.726 [0.706, 0.744] | 0.500 [0.466, 0.539] | 0.773 [0.759, 0.787] | 0.718 · 0.526 | 0.791 · 0.625 | 0.725 · 0.529 | 0.570 · 0.174 | 0.759 · 0.412 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.719 [0.701, 0.737] | 0.466 [0.444, 0.497] | 0.759 [0.746, 0.774] | 0.671 · 0.557 | 0.799 · 0.595 | 0.731 · 0.447 | 0.522 · 0.173 | 0.764 · 0.438 |
| **six-head small ResNet, SGD, UPGrad** | 0.654 [0.635, 0.671] | 0.358 [0.344, 0.380] | 0.688 [0.672, 0.703] | 0.702 · 0.518 | 0.787 · 0.643 | 0.501 · 0.288 | 0.543 · 0.251 | 0.666 · 0.236 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.494 · 0.441 | 0.367 · 0.004 | 0.472 · 0.552 | 0.526 · 0.119 |
| **six-head small ResNet, SGD, MGDA** | 0.554 · 0.522 | 0.478 · 0.005 | 0.489 · 0.536 | 0.531 · 0.125 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.452 · 0.433 | 0.474 · 0.005 | 0.491 · 0.545 | 0.537 · 0.116 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.591 · 0.482 | 0.406 · 0.004 | 0.498 · 0.523 | 0.531 · 0.146 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.474 · 0.455 | 0.410 · 0.006 | 0.454 · 0.520 | 0.549 · 0.132 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.506 · 0.469 | 0.494 · 0.005 | 0.501 · 0.587 | 0.523 · 0.129 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.494 · 0.497 | 0.458 · 0.005 | 0.506 · 0.558 | 0.551 · 0.123 |
| **six-head small ResNet, SGD, UPGrad** | 0.506 · 0.457 | 0.847 · 0.021 | 0.462 · 0.557 | 0.527 · 0.115 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.699 [0.688, 0.710] | 0.852 [0.845, 0.860] | 0.758 [0.748, 0.769] | 0.669 · 0.879 | 0.695 · 0.871 | 0.773 · 0.912 | 0.658 · 0.778 | 0.725 · 0.881 |
| **six-head small ResNet, SGD, MGDA** | 0.660 [0.647, 0.674] | 0.841 [0.834, 0.849] | 0.734 [0.723, 0.744] | 0.666 · 0.811 | 0.642 · 0.866 | 0.672 · 0.882 | 0.669 · 0.762 | 0.684 · 0.868 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.661 [0.643, 0.678] | 0.831 [0.820, 0.843] | 0.741 [0.727, 0.755] | 0.624 · 0.861 | 0.703 · 0.861 | 0.711 · 0.908 | 0.673 · 0.777 | 0.604 · 0.794 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.677 [0.660, 0.694] | 0.837 [0.827, 0.848] | 0.743 [0.729, 0.756] | 0.668 · 0.833 | 0.686 · 0.874 | 0.725 · 0.903 | 0.656 · 0.788 | 0.675 · 0.844 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.698 [0.685, 0.713] | 0.828 [0.815, 0.841] | 0.751 [0.739, 0.763] | 0.668 · 0.845 | 0.695 · 0.838 | 0.761 · 0.908 | 0.685 · 0.774 | 0.698 · 0.880 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.685 [0.670, 0.700] | 0.840 [0.832, 0.848] | 0.751 [0.740, 0.762] | 0.671 · 0.859 | 0.684 · 0.853 | 0.710 · 0.903 | 0.673 · 0.791 | 0.720 · 0.881 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.692 [0.679, 0.704] | 0.853 [0.846, 0.860] | 0.766 [0.755, 0.775] | 0.649 · 0.861 | 0.684 · 0.851 | 0.768 · 0.915 | 0.673 · 0.792 | 0.698 · 0.878 |
| **six-head small ResNet, SGD, UPGrad** | 0.697 [0.684, 0.710] | 0.857 [0.848, 0.866] | 0.759 [0.746, 0.773] | 0.674 · 0.876 | 0.678 · 0.860 | 0.745 · 0.906 | 0.677 · 0.795 | 0.721 · 0.876 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.493 · 0.524 | 0.605 · 0.958 | 0.517 · 0.413 | 0.491 · 0.699 |
| **six-head small ResNet, SGD, MGDA** | 0.483 · 0.516 | 0.498 · 0.975 | 0.519 · 0.391 | 0.448 · 0.705 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.470 · 0.552 | 0.545 · 0.960 | 0.528 · 0.455 | 0.512 · 0.696 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.487 · 0.544 | 0.539 · 0.961 | 0.549 · 0.430 | 0.490 · 0.714 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.516 · 0.553 | 0.537 · 0.950 | 0.528 · 0.467 | 0.508 · 0.712 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.502 · 0.527 | 0.522 · 0.962 | 0.531 · 0.479 | 0.495 · 0.680 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.476 · 0.537 | 0.539 · 0.959 | 0.531 · 0.464 | 0.500 · 0.733 |
| **six-head small ResNet, SGD, UPGrad** | 0.493 · 0.562 | 0.603 · 0.972 | 0.527 · 0.414 | 0.506 · 0.685 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.596 [0.582, 0.610] | 0.649 [0.628, 0.676] | 0.645 [0.630, 0.660] | 0.569 · 0.723 | 0.584 · 0.659 | 0.672 · 0.799 | 0.555 · 0.551 | 0.629 · 0.640 |
| **six-head small ResNet, SGD, MGDA** | 0.574 [0.557, 0.590] | 0.631 [0.612, 0.652] | 0.614 [0.597, 0.630] | 0.589 · 0.726 | 0.602 · 0.676 | 0.514 · 0.685 | 0.585 · 0.524 | 0.631 · 0.605 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.594 [0.575, 0.613] | 0.649 [0.625, 0.676] | 0.655 [0.638, 0.673] | 0.564 · 0.736 | 0.610 · 0.639 | 0.651 · 0.799 | 0.561 · 0.542 | 0.601 · 0.629 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.581 [0.561, 0.601] | 0.629 [0.606, 0.656] | 0.634 [0.616, 0.652] | 0.605 · 0.726 | 0.594 · 0.648 | 0.592 · 0.762 | 0.510 · 0.558 | 0.635 · 0.579 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.620 [0.604, 0.636] | 0.661 [0.641, 0.685] | 0.661 [0.646, 0.677] | 0.598 · 0.739 | 0.590 · 0.664 | 0.728 · 0.800 | 0.597 · 0.566 | 0.607 · 0.648 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.609 [0.592, 0.626] | 0.642 [0.628, 0.664] | 0.652 [0.639, 0.666] | 0.606 · 0.733 | 0.578 · 0.619 | 0.666 · 0.789 | 0.569 · 0.569 | 0.667 · 0.670 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.602 [0.588, 0.617] | 0.672 [0.652, 0.695] | 0.666 [0.652, 0.679] | 0.590 · 0.736 | 0.578 · 0.649 | 0.685 · 0.783 | 0.561 · 0.580 | 0.607 · 0.669 |
| **six-head small ResNet, SGD, UPGrad** | 0.594 [0.578, 0.610] | 0.641 [0.617, 0.670] | 0.642 [0.623, 0.662] | 0.578 · 0.723 | 0.587 · 0.615 | 0.629 · 0.773 | 0.567 · 0.574 | 0.621 · 0.621 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.493 · 0.524 | 0.517 · 0.413 | 0.491 · 0.699 |
| **six-head small ResNet, SGD, MGDA** | 0.483 · 0.516 | 0.519 · 0.391 | 0.448 · 0.705 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.470 · 0.552 | 0.528 · 0.455 | 0.512 · 0.696 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.487 · 0.544 | 0.549 · 0.430 | 0.490 · 0.714 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.516 · 0.553 | 0.528 · 0.467 | 0.508 · 0.712 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.502 · 0.527 | 0.531 · 0.479 | 0.495 · 0.680 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.476 · 0.537 | 0.531 · 0.464 | 0.500 · 0.733 |
| **six-head small ResNet, SGD, UPGrad** | 0.493 · 0.562 | 0.527 · 0.414 | 0.506 · 0.685 |
