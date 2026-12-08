# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_wd0.1`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, UPGrad: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.863 [0.849, 0.877] | 0.947 [0.941, 0.953] | 0.974 [0.971, 0.978] | 0.415 · 0.596 | 0.970 · 0.999 | 1.000 · 1.000 | 0.985 · 0.981 | 0.945 · 1.000 |
| **six-head small ResNet, AdamW, MGDA** | 0.838 [0.822, 0.853] | 0.898 [0.884, 0.913] | 0.959 [0.953, 0.964] | 0.510 · 0.552 | 0.950 · 0.978 | 0.960 · 0.988 | 0.905 · 0.938 | 0.865 · 0.981 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.762 [0.748, 0.775] | 0.876 [0.866, 0.886] | 0.931 [0.925, 0.937] | 0.455 · 0.597 | 0.965 · 0.996 | 0.980 · 0.997 | 0.720 · 0.951 | 0.690 · 0.831 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.810 [0.792, 0.827] | 0.878 [0.864, 0.891] | 0.937 [0.930, 0.943] | 0.645 · 0.593 | 0.830 · 0.934 | 0.985 · 1.000 | 0.675 · 0.860 | 0.915 · 0.983 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.839 [0.823, 0.855] | 0.895 [0.878, 0.911] | 0.944 [0.937, 0.951] | 0.605 · 0.645 | 0.825 · 0.931 | 0.960 · 0.982 | 0.945 · 0.974 | 0.860 · 0.925 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.760 [0.744, 0.776] | 0.882 [0.869, 0.894] | 0.939 [0.932, 0.947] | 0.495 · 0.608 | 0.870 · 0.969 | 0.975 · 0.994 | 0.610 · 0.834 | 0.850 · 0.923 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.805 [0.790, 0.820] | 0.823 [0.810, 0.838] | 0.910 [0.902, 0.918] | 0.555 · 0.618 | 0.990 · 0.997 | 1.000 · 1.000 | 0.795 · 0.952 | 0.685 · 0.939 |
| **six-head small ResNet, AdamW, UPGrad** | 0.885 [0.868, 0.901] | 0.944 [0.934, 0.954] | 0.973 [0.967, 0.978] | 0.590 · 0.646 | 0.980 · 0.991 | 1.000 · 1.000 | 0.970 · 0.994 | 0.885 · 0.989 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.622 [0.599, 0.643] | 0.460 [0.434, 0.491] | 0.651 [0.632, 0.668] | 0.617 · 0.552 | 0.701 · 0.599 | 0.578 · 0.578 | 0.573 · 0.227 | 0.636 · 0.436 |
| **six-head small ResNet, AdamW, MGDA** | 0.583 [0.563, 0.601] | 0.462 [0.439, 0.492] | 0.652 [0.636, 0.667] | 0.631 · 0.547 | 0.624 · 0.646 | 0.500 · 0.462 | 0.590 · 0.382 | 0.660 · 0.406 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.611 [0.593, 0.628] | 0.462 [0.442, 0.493] | 0.663 [0.645, 0.680] | 0.584 · 0.509 | 0.693 · 0.654 | 0.500 · 0.520 | 0.543 · 0.256 | 0.642 · 0.432 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.596 [0.578, 0.614] | 0.466 [0.447, 0.491] | 0.649 [0.634, 0.663] | 0.636 · 0.499 | 0.598 · 0.559 | 0.530 · 0.560 | 0.528 · 0.244 | 0.699 · 0.426 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.620 [0.599, 0.641] | 0.458 [0.435, 0.490] | 0.654 [0.635, 0.674] | 0.621 · 0.516 | 0.656 · 0.591 | 0.608 · 0.575 | 0.550 · 0.259 | 0.696 · 0.451 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.604 [0.588, 0.619] | 0.506 [0.481, 0.540] | 0.682 [0.664, 0.697] | 0.625 · 0.563 | 0.701 · 0.658 | 0.523 · 0.456 | 0.550 · 0.214 | 0.640 · 0.565 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.608 [0.596, 0.620] | 0.457 [0.444, 0.480] | 0.654 [0.642, 0.666] | 0.646 · 0.561 | 0.701 · 0.633 | 0.500 · 0.595 | 0.526 · 0.203 | 0.675 · 0.404 |
| **six-head small ResNet, AdamW, UPGrad** | 0.650 [0.635, 0.666] | 0.500 [0.472, 0.538] | 0.683 [0.668, 0.699] | 0.694 · 0.601 | 0.699 · 0.638 | 0.503 · 0.527 | 0.589 · 0.259 | 0.703 · 0.450 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.489 · 0.401 | 0.510 · 0.517 | 0.516 · 0.154 |
| **six-head small ResNet, AdamW, MGDA** | 0.436 · 0.372 | 0.516 · 0.520 | 0.500 · 0.174 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.598 · 0.522 | 0.461 · 0.482 | 0.488 · 0.122 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.505 · 0.503 | 0.443 · 0.488 | 0.505 · 0.109 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.519 · 0.498 | 0.478 · 0.482 | 0.515 · 0.127 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.504 · 0.524 | 0.418 · 0.550 | 0.496 · 0.098 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.528 · 0.435 | 0.427 · 0.491 | 0.515 · 0.095 |
| **six-head small ResNet, AdamW, UPGrad** | 0.589 · 0.496 | 0.489 · 0.549 | 0.517 · 0.170 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.684 [0.664, 0.705] | 0.439 [0.415, 0.471] | 0.731 [0.718, 0.745] | 0.688 · 0.520 | 0.791 · 0.587 | 0.589 · 0.573 | 0.650 · 0.219 | 0.698 · 0.436 |
| **six-head small ResNet, AdamW, MGDA** | 0.633 [0.614, 0.650] | 0.447 [0.424, 0.478] | 0.739 [0.725, 0.751] | 0.693 · 0.535 | 0.665 · 0.641 | 0.500 · 0.455 | 0.652 · 0.381 | 0.733 · 0.402 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.668 [0.652, 0.683] | 0.438 [0.418, 0.468] | 0.724 [0.707, 0.741] | 0.688 · 0.499 | 0.761 · 0.637 | 0.500 · 0.504 | 0.583 · 0.254 | 0.731 · 0.424 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.658 [0.641, 0.675] | 0.434 [0.413, 0.459] | 0.715 [0.702, 0.729] | 0.675 · 0.443 | 0.672 · 0.519 | 0.540 · 0.541 | 0.618 · 0.239 | 0.788 · 0.426 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.671 [0.649, 0.691] | 0.391 [0.368, 0.423] | 0.696 [0.678, 0.715] | 0.696 · 0.487 | 0.656 · 0.391 | 0.621 · 0.554 | 0.639 · 0.249 | 0.759 · 0.431 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.685 [0.670, 0.699] | 0.494 [0.469, 0.530] | 0.759 [0.745, 0.772] | 0.719 · 0.555 | 0.769 · 0.643 | 0.571 · 0.452 | 0.639 · 0.198 | 0.738 · 0.562 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.636 [0.623, 0.647] | 0.423 [0.410, 0.445] | 0.706 [0.696, 0.716] | 0.654 · 0.532 | 0.625 · 0.612 | 0.500 · 0.585 | 0.612 · 0.198 | 0.772 · 0.402 |
| **six-head small ResNet, AdamW, UPGrad** | 0.700 [0.685, 0.714] | 0.481 [0.453, 0.518] | 0.750 [0.737, 0.763] | 0.784 · 0.593 | 0.754 · 0.626 | 0.505 · 0.523 | 0.630 · 0.245 | 0.777 · 0.444 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.489 · 0.401 | 0.486 · 0.004 | 0.510 · 0.517 | 0.516 · 0.154 |
| **six-head small ResNet, AdamW, MGDA** | 0.436 · 0.372 | 0.498 · 0.005 | 0.516 · 0.520 | 0.500 · 0.174 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.598 · 0.522 | 0.476 · 0.005 | 0.461 · 0.482 | 0.488 · 0.122 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.505 · 0.503 | 0.432 · 0.007 | 0.443 · 0.488 | 0.505 · 0.109 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.519 · 0.498 | 0.428 · 0.005 | 0.478 · 0.482 | 0.515 · 0.127 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.504 · 0.524 | 0.478 · 0.004 | 0.418 · 0.550 | 0.496 · 0.098 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.528 · 0.435 | 0.349 · 0.005 | 0.427 · 0.491 | 0.515 · 0.095 |
| **six-head small ResNet, AdamW, UPGrad** | 0.589 · 0.496 | 0.478 · 0.004 | 0.489 · 0.549 | 0.517 · 0.170 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.689 [0.675, 0.702] | 0.841 [0.833, 0.849] | 0.754 [0.743, 0.765] | 0.635 · 0.830 | 0.687 · 0.873 | 0.727 · 0.872 | 0.669 · 0.781 | 0.714 · 0.861 |
| **six-head small ResNet, AdamW, MGDA** | 0.675 [0.660, 0.689] | 0.850 [0.841, 0.860] | 0.753 [0.741, 0.765] | 0.625 · 0.855 | 0.628 · 0.854 | 0.731 · 0.907 | 0.681 · 0.787 | 0.699 · 0.877 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.676 [0.660, 0.693] | 0.835 [0.825, 0.845] | 0.741 [0.729, 0.752] | 0.652 · 0.868 | 0.671 · 0.848 | 0.702 · 0.912 | 0.652 · 0.791 | 0.683 · 0.788 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.669 [0.652, 0.686] | 0.839 [0.830, 0.848] | 0.738 [0.725, 0.751] | 0.683 · 0.873 | 0.589 · 0.850 | 0.697 · 0.899 | 0.660 · 0.807 | 0.709 · 0.868 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.679 [0.663, 0.697] | 0.836 [0.825, 0.848] | 0.747 [0.733, 0.762] | 0.627 · 0.839 | 0.635 · 0.844 | 0.755 · 0.896 | 0.677 · 0.782 | 0.699 · 0.860 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.675 [0.661, 0.690] | 0.840 [0.833, 0.848] | 0.742 [0.729, 0.755] | 0.623 · 0.818 | 0.625 · 0.851 | 0.689 · 0.863 | 0.675 · 0.793 | 0.717 · 0.875 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.665 [0.647, 0.685] | 0.832 [0.823, 0.842] | 0.734 [0.720, 0.747] | 0.649 · 0.794 | 0.671 · 0.843 | 0.712 · 0.905 | 0.627 · 0.795 | 0.695 · 0.880 |
| **six-head small ResNet, AdamW, UPGrad** | 0.688 [0.672, 0.704] | 0.849 [0.841, 0.857] | 0.761 [0.749, 0.772] | 0.633 · 0.857 | 0.670 · 0.870 | 0.738 · 0.908 | 0.669 · 0.782 | 0.735 · 0.883 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.502 · 0.582 | 0.547 · 0.942 | 0.510 · 0.381 | 0.481 · 0.693 |
| **six-head small ResNet, AdamW, MGDA** | 0.502 · 0.550 | 0.485 · 0.966 | 0.511 · 0.368 | 0.515 · 0.745 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.506 · 0.544 | 0.533 · 0.957 | 0.511 · 0.351 | 0.479 · 0.665 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.505 · 0.593 | 0.485 · 0.958 | 0.520 · 0.379 | 0.465 · 0.688 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.490 · 0.522 | 0.547 · 0.943 | 0.519 · 0.398 | 0.513 · 0.719 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.507 · 0.552 | 0.496 · 0.967 | 0.527 · 0.406 | 0.499 · 0.669 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.497 · 0.575 | 0.524 · 0.958 | 0.513 · 0.360 | 0.494 · 0.653 |
| **six-head small ResNet, AdamW, UPGrad** | 0.493 · 0.544 | 0.531 · 0.947 | 0.501 · 0.392 | 0.535 · 0.718 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.591 [0.575, 0.608] | 0.645 [0.623, 0.669] | 0.643 [0.627, 0.658] | 0.571 · 0.707 | 0.571 · 0.655 | 0.607 · 0.752 | 0.562 · 0.542 | 0.627 · 0.638 |
| **six-head small ResNet, AdamW, MGDA** | 0.610 [0.592, 0.627] | 0.666 [0.644, 0.691] | 0.649 [0.632, 0.667] | 0.582 · 0.727 | 0.592 · 0.663 | 0.639 · 0.785 | 0.575 · 0.570 | 0.652 · 0.668 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.578 [0.558, 0.598] | 0.621 [0.602, 0.645] | 0.629 [0.614, 0.644] | 0.600 · 0.714 | 0.560 · 0.603 | 0.554 · 0.789 | 0.511 · 0.533 | 0.639 · 0.601 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.566 [0.545, 0.586] | 0.628 [0.606, 0.651] | 0.621 [0.602, 0.640] | 0.606 · 0.758 | 0.530 · 0.597 | 0.543 · 0.751 | 0.555 · 0.588 | 0.583 · 0.614 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.601 [0.582, 0.623] | 0.633 [0.607, 0.664] | 0.636 [0.616, 0.656] | 0.552 · 0.704 | 0.600 · 0.594 | 0.686 · 0.788 | 0.553 · 0.559 | 0.618 · 0.593 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.578 [0.559, 0.597] | 0.622 [0.601, 0.647] | 0.628 [0.608, 0.647] | 0.586 · 0.718 | 0.566 · 0.601 | 0.525 · 0.697 | 0.515 · 0.540 | 0.636 · 0.595 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.594 [0.571, 0.617] | 0.619 [0.597, 0.645] | 0.628 [0.610, 0.646] | 0.584 · 0.691 | 0.643 · 0.647 | 0.582 · 0.760 | 0.553 · 0.546 | 0.644 · 0.615 |
| **six-head small ResNet, AdamW, UPGrad** | 0.582 [0.562, 0.602] | 0.649 [0.624, 0.679] | 0.651 [0.633, 0.668] | 0.543 · 0.700 | 0.579 · 0.684 | 0.615 · 0.787 | 0.539 · 0.531 | 0.642 · 0.614 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.502 · 0.582 | 0.510 · 0.381 | 0.481 · 0.693 |
| **six-head small ResNet, AdamW, MGDA** | 0.502 · 0.550 | 0.511 · 0.368 | 0.515 · 0.745 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.506 · 0.544 | 0.511 · 0.351 | 0.479 · 0.665 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.505 · 0.593 | 0.520 · 0.379 | 0.465 · 0.688 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.490 · 0.522 | 0.519 · 0.398 | 0.513 · 0.719 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.507 · 0.552 | 0.527 · 0.406 | 0.499 · 0.669 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.497 · 0.575 | 0.513 · 0.360 | 0.494 · 0.653 |
| **six-head small ResNet, AdamW, UPGrad** | 0.493 · 0.544 | 0.501 · 0.392 | 0.535 · 0.718 |
