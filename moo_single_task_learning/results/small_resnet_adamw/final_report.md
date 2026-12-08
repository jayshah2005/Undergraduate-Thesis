# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `moo_single_task_learning/results/small_resnet_adamw`.

**What finished.**

- six-head small ResNet, AdamW, LS: 5 seeds × 5 folds
- six-head small ResNet, AdamW, MGDA: 5 seeds × 5 folds
- six-head small ResNet, AdamW, MGDA-GN: 5 seeds × 5 folds
- six-head small ResNet, AdamW, MGDA-LN: 5 seeds × 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: 5 seeds × 5 folds
- six-head small ResNet, AdamW, SVD-PGA: 5 seeds × 5 folds
- six-head small ResNet, AdamW, OSNMF-PGA: 5 seeds × 5 folds
- six-head small ResNet, AdamW, UPGrad: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.906 [0.895, 0.917] | 0.968 [0.963, 0.972] | 0.985 [0.982, 0.987] | 0.600 · 0.657 | 0.985 · 1.000 | 0.995 · 1.000 | 0.970 · 0.996 | 0.980 · 0.998 |
| **six-head small ResNet, AdamW, MGDA** | 0.876 [0.862, 0.890] | 0.934 [0.924, 0.942] | 0.964 [0.959, 0.968] | 0.630 · 0.668 | 0.910 · 0.958 | 0.995 · 0.999 | 0.940 · 0.968 | 0.905 · 0.992 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.864 [0.850, 0.878] | 0.929 [0.921, 0.936] | 0.954 [0.949, 0.959] | 0.595 · 0.650 | 0.985 · 0.999 | 0.985 · 1.000 | 0.860 · 0.934 | 0.895 · 0.961 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.866 [0.853, 0.879] | 0.946 [0.938, 0.954] | 0.975 [0.971, 0.979] | 0.560 · 0.622 | 0.985 · 0.985 | 0.980 · 0.998 | 0.955 · 0.982 | 0.850 · 0.991 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.879 [0.864, 0.893] | 0.941 [0.931, 0.950] | 0.968 [0.963, 0.973] | 0.660 · 0.685 | 0.960 · 0.989 | 0.975 · 0.999 | 0.955 · 0.980 | 0.845 · 0.968 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.816 [0.801, 0.831] | 0.922 [0.913, 0.931] | 0.960 [0.954, 0.965] | 0.575 · 0.711 | 0.970 · 0.996 | 0.990 · 0.999 | 0.710 · 0.953 | 0.835 · 0.932 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.884 [0.872, 0.897] | 0.938 [0.929, 0.947] | 0.962 [0.956, 0.967] | 0.620 · 0.707 | 0.970 · 0.994 | 1.000 · 1.000 | 0.870 · 0.965 | 0.960 · 0.967 |
| **six-head small ResNet, AdamW, UPGrad** | 0.907 [0.896, 0.918] | 0.962 [0.956, 0.968] | 0.982 [0.979, 0.985] | 0.600 · 0.662 | 0.980 · 0.993 | 1.000 · 1.000 | 0.985 · 0.981 | 0.970 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.611 [0.603, 0.619] | 0.474 [0.453, 0.503] | 0.643 [0.631, 0.655] | 0.629 · 0.536 | 0.709 · 0.639 | 0.500 · 0.481 | 0.533 · 0.251 | 0.708 · 0.419 |
| **six-head small ResNet, AdamW, MGDA** | 0.635 [0.620, 0.650] | 0.487 [0.466, 0.515] | 0.666 [0.654, 0.678] | 0.676 · 0.558 | 0.701 · 0.622 | 0.500 · 0.471 | 0.535 · 0.238 | 0.633 · 0.427 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.630 [0.615, 0.646] | 0.484 [0.467, 0.509] | 0.683 [0.672, 0.695] | 0.676 · 0.536 | 0.709 · 0.617 | 0.595 · 0.578 | 0.533 · 0.318 | 0.652 · 0.401 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.630 [0.614, 0.645] | 0.501 [0.478, 0.529] | 0.683 [0.670, 0.696] | 0.670 · 0.535 | 0.693 · 0.647 | 0.502 · 0.551 | 0.530 · 0.224 | 0.696 · 0.433 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.617 [0.598, 0.637] | 0.479 [0.453, 0.511] | 0.665 [0.649, 0.681] | 0.623 · 0.532 | 0.701 · 0.635 | 0.557 · 0.523 | 0.528 · 0.247 | 0.657 · 0.449 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.641 [0.625, 0.656] | 0.488 [0.471, 0.510] | 0.683 [0.670, 0.695] | 0.651 · 0.546 | 0.701 · 0.634 | 0.604 · 0.574 | 0.554 · 0.236 | 0.703 · 0.416 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.618 [0.611, 0.624] | 0.468 [0.447, 0.497] | 0.668 [0.658, 0.678] | 0.697 · 0.541 | 0.709 · 0.636 | 0.500 · 0.591 | 0.533 · 0.217 | 0.690 · 0.416 |
| **six-head small ResNet, AdamW, UPGrad** | 0.620 [0.605, 0.635] | 0.490 [0.464, 0.523] | 0.678 [0.665, 0.690] | 0.664 · 0.577 | 0.701 · 0.618 | 0.519 · 0.532 | 0.547 · 0.293 | 0.679 · 0.425 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.509 · 0.449 | 0.435 · 0.540 | 0.524 · 0.114 |
| **six-head small ResNet, AdamW, MGDA** | 0.593 · 0.509 | 0.477 · 0.530 | 0.496 · 0.125 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.493 · 0.489 | 0.454 · 0.522 | 0.500 · 0.132 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.580 · 0.519 | 0.435 · 0.539 | 0.498 · 0.129 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.491 · 0.459 | 0.453 · 0.529 | 0.520 · 0.115 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.538 · 0.468 | 0.458 · 0.524 | 0.484 · 0.104 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.507 · 0.464 | 0.435 · 0.504 | 0.500 · 0.185 |
| **six-head small ResNet, AdamW, UPGrad** | 0.505 · 0.487 | 0.462 · 0.527 | 0.493 · 0.111 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.668 [0.660, 0.677] | 0.426 [0.404, 0.455] | 0.693 [0.682, 0.702] | 0.742 · 0.525 | 0.799 · 0.630 | 0.500 · 0.477 | 0.627 · 0.249 | 0.702 · 0.290 |
| **six-head small ResNet, AdamW, MGDA** | 0.686 [0.672, 0.699] | 0.468 [0.446, 0.497] | 0.741 [0.729, 0.751] | 0.761 · 0.545 | 0.791 · 0.613 | 0.500 · 0.467 | 0.561 · 0.227 | 0.707 · 0.422 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.706 [0.691, 0.721] | 0.471 [0.453, 0.496] | 0.760 [0.750, 0.770] | 0.764 · 0.518 | 0.799 · 0.608 | 0.615 · 0.572 | 0.627 · 0.305 | 0.731 · 0.397 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.686 [0.672, 0.700] | 0.476 [0.453, 0.505] | 0.739 [0.727, 0.750] | 0.761 · 0.527 | 0.776 · 0.634 | 0.507 · 0.541 | 0.583 · 0.219 | 0.756 · 0.419 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.679 [0.660, 0.698] | 0.452 [0.425, 0.484] | 0.730 [0.716, 0.744] | 0.647 · 0.477 | 0.791 · 0.622 | 0.591 · 0.516 | 0.618 · 0.245 | 0.725 · 0.434 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.717 [0.702, 0.731] | 0.473 [0.456, 0.495] | 0.753 [0.742, 0.764] | 0.751 · 0.536 | 0.791 · 0.621 | 0.624 · 0.568 | 0.642 · 0.228 | 0.780 · 0.410 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.691 [0.685, 0.696] | 0.457 [0.438, 0.486] | 0.751 [0.742, 0.760] | 0.784 · 0.532 | 0.799 · 0.625 | 0.500 · 0.580 | 0.627 · 0.206 | 0.775 · 0.414 |
| **six-head small ResNet, AdamW, UPGrad** | 0.690 [0.677, 0.704] | 0.475 [0.450, 0.506] | 0.751 [0.741, 0.761] | 0.757 · 0.573 | 0.791 · 0.610 | 0.524 · 0.527 | 0.627 · 0.291 | 0.760 · 0.419 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.509 · 0.449 | 0.436 · 0.005 | 0.435 · 0.540 | 0.524 · 0.114 |
| **six-head small ResNet, AdamW, MGDA** | 0.593 · 0.509 | 0.496 · 0.004 | 0.477 · 0.530 | 0.496 · 0.125 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.493 · 0.489 | 0.498 · 0.004 | 0.454 · 0.522 | 0.500 · 0.132 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.580 · 0.519 | 0.484 · 0.005 | 0.435 · 0.539 | 0.498 · 0.129 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.491 · 0.459 | 0.438 · 0.005 | 0.453 · 0.529 | 0.520 · 0.115 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.538 · 0.468 | 0.496 · 0.005 | 0.458 · 0.524 | 0.484 · 0.104 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.507 · 0.464 | 0.498 · 0.006 | 0.435 · 0.504 | 0.500 · 0.185 |
| **six-head small ResNet, AdamW, UPGrad** | 0.505 · 0.487 | 0.496 · 0.005 | 0.462 · 0.527 | 0.493 · 0.111 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.695 [0.683, 0.708] | 0.848 [0.842, 0.855] | 0.760 [0.752, 0.768] | 0.671 · 0.846 | 0.684 · 0.869 | 0.743 · 0.910 | 0.671 · 0.787 | 0.718 · 0.882 |
| **six-head small ResNet, AdamW, MGDA** | 0.689 [0.676, 0.702] | 0.844 [0.836, 0.851] | 0.752 [0.742, 0.762] | 0.672 · 0.850 | 0.632 · 0.849 | 0.775 · 0.912 | 0.677 · 0.784 | 0.709 · 0.879 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.683 [0.673, 0.694] | 0.842 [0.837, 0.849] | 0.751 [0.743, 0.759] | 0.674 · 0.820 | 0.680 · 0.868 | 0.686 · 0.901 | 0.660 · 0.791 | 0.719 · 0.870 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.676 [0.664, 0.687] | 0.847 [0.839, 0.854] | 0.748 [0.738, 0.757] | 0.665 · 0.874 | 0.696 · 0.870 | 0.682 · 0.896 | 0.679 · 0.802 | 0.685 · 0.887 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.695 [0.681, 0.710] | 0.852 [0.843, 0.860] | 0.762 [0.752, 0.772] | 0.640 · 0.881 | 0.680 · 0.862 | 0.763 · 0.911 | 0.679 · 0.786 | 0.709 · 0.863 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.695 [0.681, 0.708] | 0.852 [0.844, 0.859] | 0.758 [0.749, 0.768] | 0.643 · 0.869 | 0.688 · 0.862 | 0.781 · 0.918 | 0.656 · 0.806 | 0.716 · 0.872 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.668 [0.653, 0.683] | 0.849 [0.841, 0.857] | 0.750 [0.740, 0.759] | 0.666 · 0.832 | 0.682 · 0.862 | 0.690 · 0.909 | 0.648 · 0.790 | 0.678 · 0.881 |
| **six-head small ResNet, AdamW, UPGrad** | 0.695 [0.681, 0.710] | 0.848 [0.842, 0.854] | 0.756 [0.748, 0.764] | 0.701 · 0.856 | 0.684 · 0.882 | 0.731 · 0.913 | 0.652 · 0.782 | 0.719 · 0.878 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.497 · 0.543 | 0.498 · 0.948 | 0.511 · 0.399 | 0.493 · 0.700 |
| **six-head small ResNet, AdamW, MGDA** | 0.483 · 0.512 | 0.549 · 0.950 | 0.522 · 0.403 | 0.527 · 0.705 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.481 · 0.525 | 0.496 · 0.946 | 0.506 · 0.365 | 0.475 · 0.681 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.476 · 0.558 | 0.498 · 0.958 | 0.511 · 0.366 | 0.475 · 0.684 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.480 · 0.537 | 0.494 · 0.961 | 0.528 · 0.456 | 0.522 · 0.704 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.492 · 0.530 | 0.494 · 0.960 | 0.519 · 0.395 | 0.523 · 0.674 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.498 · 0.549 | 0.541 · 0.963 | 0.495 · 0.368 | 0.465 · 0.701 |
| **six-head small ResNet, AdamW, UPGrad** | 0.539 · 0.565 | 0.498 · 0.948 | 0.508 · 0.350 | 0.475 · 0.701 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.600 [0.585, 0.616] | 0.649 [0.632, 0.671] | 0.647 [0.635, 0.660] | 0.601 · 0.721 | 0.578 · 0.650 | 0.632 · 0.797 | 0.562 · 0.542 | 0.646 · 0.624 |
| **six-head small ResNet, AdamW, MGDA** | 0.608 [0.592, 0.624] | 0.642 [0.624, 0.664] | 0.637 [0.623, 0.651] | 0.593 · 0.719 | 0.579 · 0.648 | 0.687 · 0.776 | 0.553 · 0.540 | 0.665 · 0.643 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.563 [0.550, 0.576] | 0.633 [0.618, 0.652] | 0.634 [0.621, 0.646] | 0.592 · 0.715 | 0.571 · 0.639 | 0.524 · 0.755 | 0.510 · 0.556 | 0.623 · 0.578 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.568 [0.553, 0.581] | 0.631 [0.613, 0.652] | 0.625 [0.611, 0.638] | 0.583 · 0.720 | 0.596 · 0.662 | 0.518 · 0.739 | 0.545 · 0.544 | 0.641 · 0.650 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.605 [0.586, 0.623] | 0.642 [0.621, 0.667] | 0.651 [0.637, 0.666] | 0.580 · 0.744 | 0.578 · 0.646 | 0.668 · 0.779 | 0.553 · 0.542 | 0.643 · 0.609 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.597 [0.580, 0.614] | 0.629 [0.609, 0.655] | 0.641 [0.627, 0.656] | 0.559 · 0.724 | 0.584 · 0.611 | 0.689 · 0.816 | 0.510 · 0.549 | 0.667 · 0.591 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.566 [0.549, 0.583] | 0.639 [0.619, 0.664] | 0.633 [0.618, 0.647] | 0.597 · 0.725 | 0.592 · 0.673 | 0.535 · 0.792 | 0.505 · 0.534 | 0.636 · 0.606 |
| **six-head small ResNet, AdamW, UPGrad** | 0.598 [0.580, 0.616] | 0.643 [0.629, 0.661] | 0.637 [0.624, 0.649] | 0.641 · 0.721 | 0.578 · 0.702 | 0.608 · 0.797 | 0.519 · 0.529 | 0.657 · 0.607 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.497 · 0.543 | 0.511 · 0.399 | 0.493 · 0.700 |
| **six-head small ResNet, AdamW, MGDA** | 0.483 · 0.512 | 0.522 · 0.403 | 0.527 · 0.705 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.481 · 0.525 | 0.506 · 0.365 | 0.475 · 0.681 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.476 · 0.558 | 0.511 · 0.366 | 0.475 · 0.684 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.480 · 0.537 | 0.528 · 0.456 | 0.522 · 0.704 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.492 · 0.530 | 0.519 · 0.395 | 0.523 · 0.674 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.498 · 0.549 | 0.495 · 0.368 | 0.465 · 0.701 |
| **six-head small ResNet, AdamW, UPGrad** | 0.539 · 0.565 | 0.508 · 0.350 | 0.475 · 0.701 |
