# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_lr0.003_wd0.0001`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.870 [0.860, 0.879] | 0.954 [0.947, 0.960] | 0.979 [0.976, 0.983] | 0.405 · 0.496 | 0.995 · 1.000 | 0.995 · 1.000 | 0.965 · 0.958 | 0.990 · 0.999 |
| **six-head small ResNet, AdamW, MGDA** | 0.797 [0.779, 0.814] | 0.811 [0.797, 0.825] | 0.903 [0.894, 0.910] | 0.500 · 0.567 | 0.845 · 0.925 | 0.965 · 0.982 | 0.825 · 0.881 | 0.850 · 0.938 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.808 [0.792, 0.823] | 0.863 [0.848, 0.880] | 0.933 [0.927, 0.940] | 0.560 · 0.419 | 0.950 · 0.991 | 0.960 · 0.979 | 0.700 · 0.917 | 0.870 · 0.954 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.789 [0.773, 0.805] | 0.911 [0.899, 0.922] | 0.960 [0.954, 0.965] | 0.485 · 0.547 | 0.950 · 0.977 | 0.985 · 1.000 | 0.970 · 0.989 | 0.555 · 0.863 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.828 [0.812, 0.843] | 0.904 [0.890, 0.917] | 0.955 [0.949, 0.961] | 0.480 · 0.623 | 0.920 · 0.976 | 0.990 · 1.000 | 0.895 · 0.963 | 0.855 · 0.986 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.750 [0.736, 0.764] | 0.861 [0.849, 0.874] | 0.930 [0.922, 0.936] | 0.270 · 0.456 | 0.940 · 0.990 | 0.980 · 0.998 | 0.700 · 0.918 | 0.865 · 0.982 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.772 [0.756, 0.787] | 0.866 [0.854, 0.879] | 0.928 [0.921, 0.936] | 0.400 · 0.558 | 0.910 · 0.973 | 0.985 · 0.999 | 0.660 · 0.945 | 0.905 · 0.989 |
| **six-head small ResNet, AdamW, UPGrad** | 0.905 [0.893, 0.917] | 0.943 [0.934, 0.952] | 0.968 [0.963, 0.973] | 0.610 · 0.648 | 0.985 · 0.999 | 0.990 · 0.999 | 0.970 · 0.994 | 0.970 · 0.980 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.593 [0.584, 0.602] | 0.471 [0.444, 0.504] | 0.657 [0.640, 0.673] | 0.530 · 0.483 | 0.709 · 0.628 | 0.500 · 0.518 | 0.533 · 0.240 | 0.702 · 0.421 |
| **six-head small ResNet, AdamW, MGDA** | 0.598 [0.578, 0.617] | 0.432 [0.416, 0.456] | 0.642 [0.624, 0.658] | 0.545 · 0.496 | 0.643 · 0.648 | 0.543 · 0.594 | 0.557 · 0.265 | 0.669 · 0.407 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.598 [0.583, 0.614] | 0.409 [0.391, 0.439] | 0.627 [0.608, 0.645] | 0.631 · 0.496 | 0.701 · 0.599 | 0.500 · 0.432 | 0.523 · 0.194 | 0.630 · 0.410 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.610 [0.593, 0.627] | 0.504 [0.482, 0.529] | 0.678 [0.661, 0.695] | 0.657 · 0.529 | 0.701 · 0.631 | 0.500 · 0.612 | 0.522 · 0.224 | 0.623 · 0.444 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.570 [0.552, 0.587] | 0.451 [0.424, 0.483] | 0.619 [0.605, 0.634] | 0.528 · 0.526 | 0.666 · 0.642 | 0.500 · 0.500 | 0.525 · 0.231 | 0.642 · 0.415 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.617 [0.602, 0.631] | 0.475 [0.455, 0.500] | 0.662 [0.648, 0.675] | 0.692 · 0.590 | 0.703 · 0.635 | 0.501 · 0.494 | 0.520 · 0.223 | 0.685 · 0.445 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.624 [0.611, 0.636] | 0.515 [0.488, 0.542] | 0.672 [0.659, 0.685] | 0.621 · 0.608 | 0.709 · 0.650 | 0.500 · 0.442 | 0.494 · 0.206 | 0.699 · 0.415 |
| **six-head small ResNet, AdamW, UPGrad** | 0.669 [0.654, 0.684] | 0.503 [0.479, 0.534] | 0.699 [0.685, 0.713] | 0.680 · 0.588 | 0.701 · 0.533 | 0.663 · 0.555 | 0.551 · 0.259 | 0.691 · 0.453 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.512 · 0.480 | 0.431 · 0.521 | 0.552 · 0.125 |
| **six-head small ResNet, AdamW, MGDA** | 0.538 · 0.423 | 0.492 · 0.486 | 0.501 · 0.140 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.506 · 0.394 | 0.465 · 0.480 | 0.527 · 0.124 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.547 · 0.480 | 0.434 · 0.554 | 0.521 · 0.112 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.474 · 0.375 | 0.427 · 0.545 | 0.550 · 0.121 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.506 · 0.466 | 0.436 · 0.516 | 0.493 · 0.153 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.595 · 0.518 | 0.435 · 0.573 | 0.505 · 0.159 |
| **six-head small ResNet, AdamW, UPGrad** | 0.580 · 0.499 | 0.487 · 0.556 | 0.496 · 0.110 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.651 [0.642, 0.660] | 0.389 [0.368, 0.421] | 0.700 [0.687, 0.714] | 0.681 · 0.471 | 0.795 · 0.599 | 0.500 · 0.514 | 0.627 · 0.232 | 0.671 · 0.265 |
| **six-head small ResNet, AdamW, MGDA** | 0.620 [0.601, 0.638] | 0.380 [0.364, 0.407] | 0.692 [0.675, 0.708] | 0.574 · 0.475 | 0.717 · 0.628 | 0.546 · 0.499 | 0.576 · 0.232 | 0.671 · 0.370 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.664 [0.649, 0.678] | 0.383 [0.363, 0.409] | 0.692 [0.678, 0.707] | 0.726 · 0.475 | 0.747 · 0.584 | 0.500 · 0.389 | 0.600 · 0.180 | 0.739 · 0.408 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.668 [0.652, 0.682] | 0.463 [0.442, 0.490] | 0.702 [0.684, 0.719] | 0.740 · 0.516 | 0.791 · 0.616 | 0.500 · 0.275 | 0.591 · 0.201 | 0.675 · 0.395 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.628 [0.611, 0.643] | 0.427 [0.401, 0.460] | 0.697 [0.684, 0.710] | 0.589 · 0.503 | 0.722 · 0.622 | 0.500 · 0.488 | 0.619 · 0.228 | 0.713 · 0.408 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.687 [0.674, 0.701] | 0.461 [0.441, 0.485] | 0.744 [0.732, 0.757] | 0.780 · 0.583 | 0.788 · 0.624 | 0.515 · 0.429 | 0.613 · 0.219 | 0.751 · 0.442 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.673 [0.661, 0.684] | 0.492 [0.468, 0.519] | 0.736 [0.726, 0.747] | 0.661 · 0.597 | 0.799 · 0.644 | 0.500 · 0.439 | 0.548 · 0.205 | 0.770 · 0.405 |
| **six-head small ResNet, AdamW, UPGrad** | 0.737 [0.723, 0.752] | 0.495 [0.471, 0.524] | 0.782 [0.772, 0.791] | 0.769 · 0.574 | 0.791 · 0.526 | 0.689 · 0.551 | 0.614 · 0.256 | 0.768 · 0.453 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.512 · 0.480 | 0.418 · 0.004 | 0.431 · 0.521 | 0.552 · 0.125 |
| **six-head small ResNet, AdamW, MGDA** | 0.538 · 0.423 | 0.414 · 0.010 | 0.492 · 0.486 | 0.501 · 0.140 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.506 · 0.394 | 0.460 · 0.004 | 0.465 · 0.480 | 0.527 · 0.124 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.547 · 0.480 | 0.482 · 0.026 | 0.434 · 0.554 | 0.521 · 0.112 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.474 · 0.375 | 0.426 · 0.007 | 0.427 · 0.545 | 0.550 · 0.121 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.506 · 0.466 | 0.488 · 0.019 | 0.436 · 0.516 | 0.493 · 0.153 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.595 · 0.518 | 0.454 · 0.005 | 0.435 · 0.573 | 0.505 · 0.159 |
| **six-head small ResNet, AdamW, UPGrad** | 0.580 · 0.499 | 0.496 · 0.005 | 0.487 · 0.556 | 0.496 · 0.110 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.692 [0.677, 0.707] | 0.847 [0.839, 0.855] | 0.762 [0.751, 0.772] | 0.684 · 0.805 | 0.668 · 0.861 | 0.736 · 0.911 | 0.665 · 0.785 | 0.717 · 0.882 |
| **six-head small ResNet, AdamW, MGDA** | 0.645 [0.628, 0.664] | 0.809 [0.797, 0.821] | 0.708 [0.692, 0.724] | 0.625 · 0.856 | 0.653 · 0.834 | 0.644 · 0.879 | 0.658 · 0.759 | 0.696 · 0.866 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.683 [0.667, 0.699] | 0.831 [0.818, 0.843] | 0.738 [0.724, 0.752] | 0.674 · 0.795 | 0.598 · 0.849 | 0.727 · 0.895 | 0.665 · 0.773 | 0.736 · 0.853 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.666 [0.648, 0.684] | 0.831 [0.823, 0.840] | 0.729 [0.716, 0.741] | 0.617 · 0.829 | 0.684 · 0.873 | 0.720 · 0.906 | 0.635 · 0.760 | 0.661 · 0.836 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.696 [0.682, 0.712] | 0.847 [0.838, 0.856] | 0.763 [0.749, 0.776] | 0.624 · 0.888 | 0.696 · 0.872 | 0.763 · 0.909 | 0.656 · 0.774 | 0.709 · 0.877 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.672 [0.659, 0.684] | 0.852 [0.845, 0.859] | 0.750 [0.738, 0.761] | 0.643 · 0.877 | 0.634 · 0.870 | 0.678 · 0.887 | 0.677 · 0.802 | 0.714 · 0.873 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.663 [0.647, 0.679] | 0.833 [0.824, 0.842] | 0.729 [0.715, 0.741] | 0.557 · 0.829 | 0.632 · 0.877 | 0.765 · 0.907 | 0.669 · 0.765 | 0.712 · 0.874 |
| **six-head small ResNet, AdamW, UPGrad** | 0.688 [0.675, 0.701] | 0.849 [0.842, 0.856] | 0.758 [0.748, 0.768] | 0.655 · 0.829 | 0.684 · 0.878 | 0.725 · 0.899 | 0.667 · 0.781 | 0.723 · 0.880 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.477 · 0.556 | 0.549 · 0.961 | 0.517 · 0.425 | 0.508 · 0.700 |
| **six-head small ResNet, AdamW, MGDA** | 0.474 · 0.505 | 0.561 · 0.951 | 0.509 · 0.393 | 0.445 · 0.658 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.532 · 0.599 | 0.570 · 0.956 | 0.517 · 0.404 | 0.500 · 0.706 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.488 · 0.531 | 0.483 · 0.947 | 0.510 · 0.357 | 0.513 · 0.719 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.517 · 0.547 | 0.490 · 0.951 | 0.559 · 0.480 | 0.519 · 0.716 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.487 · 0.539 | 0.492 · 0.969 | 0.524 · 0.405 | 0.507 · 0.751 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.499 · 0.576 | 0.522 · 0.958 | 0.522 · 0.345 | 0.464 · 0.653 |
| **six-head small ResNet, AdamW, UPGrad** | 0.490 · 0.540 | 0.496 · 0.951 | 0.519 · 0.399 | 0.491 · 0.709 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.582 [0.563, 0.600] | 0.651 [0.637, 0.669] | 0.655 [0.640, 0.670] | 0.602 · 0.708 | 0.532 · 0.619 | 0.625 · 0.770 | 0.532 · 0.560 | 0.636 · 0.626 |
| **six-head small ResNet, AdamW, MGDA** | 0.538 [0.517, 0.558] | 0.590 [0.569, 0.616] | 0.591 [0.569, 0.612] | 0.532 · 0.715 | 0.554 · 0.575 | 0.528 · 0.707 | 0.526 · 0.508 | 0.621 · 0.610 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.610 [0.592, 0.628] | 0.650 [0.623, 0.679] | 0.642 [0.624, 0.660] | 0.624 · 0.715 | 0.583 · 0.673 | 0.631 · 0.761 | 0.540 · 0.533 | 0.645 · 0.574 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.548 [0.526, 0.569] | 0.612 [0.591, 0.638] | 0.600 [0.580, 0.618] | 0.539 · 0.711 | 0.578 · 0.615 | 0.594 · 0.754 | 0.482 · 0.492 | 0.517 · 0.477 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.628 [0.610, 0.646] | 0.652 [0.631, 0.679] | 0.661 [0.643, 0.679] | 0.605 · 0.763 | 0.596 · 0.679 | 0.688 · 0.770 | 0.554 · 0.534 | 0.643 · 0.636 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.568 [0.553, 0.583] | 0.654 [0.635, 0.674] | 0.631 [0.613, 0.648] | 0.561 · 0.755 | 0.595 · 0.664 | 0.518 · 0.714 | 0.521 · 0.562 | 0.639 · 0.580 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.584 [0.565, 0.604] | 0.612 [0.587, 0.640] | 0.610 [0.592, 0.628] | 0.498 · 0.674 | 0.599 · 0.664 | 0.659 · 0.794 | 0.569 · 0.558 | 0.618 · 0.646 |
| **six-head small ResNet, AdamW, UPGrad** | 0.593 [0.577, 0.609] | 0.650 [0.634, 0.670] | 0.643 [0.628, 0.659] | 0.576 · 0.703 | 0.578 · 0.672 | 0.624 · 0.772 | 0.547 · 0.569 | 0.664 · 0.603 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.477 · 0.556 | 0.517 · 0.425 | 0.508 · 0.700 |
| **six-head small ResNet, AdamW, MGDA** | 0.474 · 0.505 | 0.509 · 0.393 | 0.445 · 0.658 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.532 · 0.599 | 0.517 · 0.404 | 0.500 · 0.706 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.488 · 0.531 | 0.510 · 0.357 | 0.513 · 0.719 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.517 · 0.547 | 0.559 · 0.480 | 0.519 · 0.716 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.487 · 0.539 | 0.524 · 0.405 | 0.507 · 0.751 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.499 · 0.576 | 0.522 · 0.345 | 0.464 · 0.653 |
| **six-head small ResNet, AdamW, UPGrad** | 0.490 · 0.540 | 0.519 · 0.399 | 0.491 · 0.709 |
