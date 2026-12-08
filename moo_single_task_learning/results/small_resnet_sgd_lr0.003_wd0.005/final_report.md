# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.003_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on folds 2, 5; seeds 0–4 on folds 1, 3, 4
- six-head small ResNet, SGD, MGDA-GN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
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
| **six-head small ResNet, SGD, LS** | 0.894 [0.879, 0.908] | 0.948 [0.939, 0.956] | 0.972 [0.966, 0.977] | 0.635 · 0.716 | 0.955 · 0.987 | 0.985 · 0.999 | 0.955 · 0.970 | 0.940 · 1.000 |
| **six-head small ResNet, SGD, MGDA** | 0.872 [0.859, 0.886] | 0.945 [0.935, 0.954] | 0.978 [0.973, 0.982] | 0.570 · 0.680 | 0.900 · 0.972 | 0.995 · 1.000 | 0.945 · 0.971 | 0.950 · 0.995 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.878 [0.861, 0.894] | 0.945 [0.936, 0.953] | 0.976 [0.971, 0.980] | 0.645 · 0.684 | 0.980 · 1.000 | 0.960 · 0.997 | 0.885 · 0.976 | 0.920 · 0.991 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.861 [0.846, 0.877] | 0.917 [0.906, 0.929] | 0.958 [0.952, 0.964] | 0.485 · 0.577 | 0.940 · 0.986 | 1.000 · 1.000 | 0.925 · 0.951 | 0.955 · 0.998 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.890 [0.875, 0.905] | 0.957 [0.949, 0.965] | 0.981 [0.978, 0.985] | 0.610 · 0.682 | 0.940 · 0.998 | 0.995 · 0.997 | 0.935 · 0.997 | 0.970 · 0.989 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.885 [0.868, 0.902] | 0.927 [0.916, 0.938] | 0.966 [0.960, 0.972] | 0.635 · 0.674 | 0.970 · 0.987 | 0.970 · 0.997 | 0.925 · 0.967 | 0.925 · 0.987 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.895 [0.879, 0.910] | 0.946 [0.937, 0.955] | 0.977 [0.972, 0.980] | 0.640 · 0.680 | 0.995 · 1.000 | 0.980 · 0.999 | 0.960 · 0.982 | 0.900 · 0.988 |
| **six-head small ResNet, SGD, UPGrad** | 0.898 [0.886, 0.910] | 0.955 [0.948, 0.961] | 0.973 [0.968, 0.977] | 0.570 · 0.639 | 0.990 · 0.999 | 0.995 · 1.000 | 0.965 · 0.993 | 0.970 · 0.997 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.641 [0.621, 0.661] | 0.516 [0.495, 0.541] | 0.691 [0.673, 0.707] | 0.669 · 0.576 | 0.693 · 0.635 | 0.609 · 0.510 | 0.530 · 0.262 | 0.691 · 0.439 |
| **six-head small ResNet, SGD, MGDA** | 0.626 [0.612, 0.639] | 0.492 [0.474, 0.518] | 0.688 [0.674, 0.701] | 0.681 · 0.531 | 0.699 · 0.593 | 0.500 · 0.422 | 0.559 · 0.281 | 0.703 · 0.379 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.638 [0.618, 0.656] | 0.442 [0.421, 0.471] | 0.662 [0.643, 0.680] | 0.675 · 0.575 | 0.709 · 0.640 | 0.568 · 0.497 | 0.513 · 0.214 | 0.697 · 0.418 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.612 [0.590, 0.632] | 0.470 [0.452, 0.494] | 0.658 [0.641, 0.677] | 0.595 · 0.525 | 0.699 · 0.621 | 0.558 · 0.502 | 0.499 · 0.232 | 0.662 · 0.377 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.644 [0.624, 0.663] | 0.500 [0.470, 0.537] | 0.685 [0.664, 0.704] | 0.621 · 0.517 | 0.699 · 0.656 | 0.568 · 0.505 | 0.515 · 0.206 | 0.679 · 0.485 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.617 [0.598, 0.635] | 0.447 [0.426, 0.475] | 0.651 [0.634, 0.667] | 0.654 · 0.542 | 0.701 · 0.631 | 0.637 · 0.472 | 0.524 · 0.223 | 0.554 · 0.406 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.639 [0.617, 0.659] | 0.464 [0.445, 0.494] | 0.669 [0.651, 0.686] | 0.645 · 0.519 | 0.701 · 0.643 | 0.594 · 0.488 | 0.530 · 0.232 | 0.687 · 0.425 |
| **six-head small ResNet, SGD, UPGrad** | 0.640 [0.622, 0.658] | 0.502 [0.476, 0.535] | 0.686 [0.671, 0.700] | 0.666 · 0.601 | 0.693 · 0.620 | 0.578 · 0.450 | 0.552 · 0.279 | 0.704 · 0.457 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.556 · 0.529 | 0.441 · 0.557 | 0.506 · 0.120 |
| **six-head small ResNet, SGD, MGDA** | 0.517 · 0.452 | 0.477 · 0.537 | 0.500 · 0.220 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.493 · 0.467 | 0.484 · 0.456 | 0.475 · 0.103 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.534 · 0.435 | 0.431 · 0.539 | 0.533 · 0.105 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.599 · 0.586 | 0.432 · 0.510 | 0.562 · 0.124 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.498 · 0.457 | 0.465 · 0.480 | 0.482 · 0.104 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.485 · 0.525 | 0.489 · 0.487 | 0.522 · 0.104 |
| **six-head small ResNet, SGD, UPGrad** | 0.505 · 0.538 | 0.468 · 0.535 | 0.508 · 0.123 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.686 [0.667, 0.704] | 0.443 [0.422, 0.475] | 0.740 [0.725, 0.754] | 0.758 · 0.571 | 0.783 · 0.629 | 0.636 · 0.505 | 0.615 · 0.247 | 0.627 · 0.303 |
| **six-head small ResNet, SGD, MGDA** | 0.678 [0.664, 0.690] | 0.443 [0.424, 0.472] | 0.742 [0.729, 0.754] | 0.768 · 0.523 | 0.713 · 0.508 | 0.500 · 0.419 | 0.635 · 0.270 | 0.780 · 0.376 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.725 [0.709, 0.742] | 0.436 [0.416, 0.464] | 0.756 [0.744, 0.769] | 0.759 · 0.573 | 0.799 · 0.627 | 0.656 · 0.491 | 0.597 · 0.210 | 0.783 · 0.414 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.654 [0.633, 0.675] | 0.419 [0.399, 0.444] | 0.712 [0.698, 0.727] | 0.588 · 0.445 | 0.776 · 0.610 | 0.582 · 0.498 | 0.566 · 0.227 | 0.712 · 0.354 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.694 [0.676, 0.712] | 0.468 [0.438, 0.508] | 0.741 [0.724, 0.758] | 0.705 · 0.466 | 0.783 · 0.643 | 0.647 · 0.498 | 0.562 · 0.197 | 0.658 · 0.446 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.677 [0.659, 0.694] | 0.362 [0.348, 0.387] | 0.692 [0.679, 0.706] | 0.752 · 0.535 | 0.791 · 0.618 | 0.695 · 0.464 | 0.615 · 0.210 | 0.515 · 0.245 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.720 [0.700, 0.739] | 0.453 [0.433, 0.483] | 0.754 [0.741, 0.766] | 0.709 · 0.487 | 0.791 · 0.630 | 0.682 · 0.482 | 0.615 · 0.219 | 0.765 · 0.422 |
| **six-head small ResNet, SGD, UPGrad** | 0.721 [0.704, 0.737] | 0.495 [0.468, 0.527] | 0.773 [0.760, 0.784] | 0.761 · 0.597 | 0.783 · 0.611 | 0.627 · 0.431 | 0.636 · 0.276 | 0.791 · 0.457 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.556 · 0.529 | 0.406 · 0.005 | 0.441 · 0.557 | 0.506 · 0.120 |
| **six-head small ResNet, SGD, MGDA** | 0.517 · 0.452 | 0.458 · 0.005 | 0.477 · 0.537 | 0.500 · 0.220 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.493 · 0.467 | 0.500 · 0.007 | 0.484 · 0.456 | 0.475 · 0.103 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.534 · 0.435 | 0.420 · 0.004 | 0.431 · 0.539 | 0.533 · 0.105 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.599 · 0.586 | 0.410 · 0.007 | 0.432 · 0.510 | 0.562 · 0.124 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.498 · 0.457 | 0.394 · 0.005 | 0.465 · 0.480 | 0.482 · 0.104 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.485 · 0.525 | 0.480 · 0.007 | 0.489 · 0.487 | 0.522 · 0.104 |
| **six-head small ResNet, SGD, UPGrad** | 0.505 · 0.538 | 0.496 · 0.024 | 0.468 · 0.535 | 0.508 · 0.123 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.701 [0.686, 0.714] | 0.847 [0.839, 0.854] | 0.751 [0.742, 0.760] | 0.669 · 0.851 | 0.684 · 0.880 | 0.753 · 0.912 | 0.669 · 0.777 | 0.715 · 0.873 |
| **six-head small ResNet, SGD, MGDA** | 0.700 [0.689, 0.711] | 0.846 [0.837, 0.855] | 0.760 [0.751, 0.768] | 0.661 · 0.812 | 0.685 · 0.852 | 0.787 · 0.911 | 0.667 · 0.773 | 0.706 · 0.875 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.698 [0.682, 0.714] | 0.858 [0.850, 0.867] | 0.766 [0.755, 0.777] | 0.657 · 0.856 | 0.684 · 0.855 | 0.776 · 0.907 | 0.690 · 0.789 | 0.680 · 0.870 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.667 [0.653, 0.681] | 0.840 [0.832, 0.849] | 0.745 [0.734, 0.756] | 0.621 · 0.799 | 0.684 · 0.852 | 0.672 · 0.880 | 0.658 · 0.767 | 0.690 · 0.881 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.691 [0.675, 0.706] | 0.841 [0.833, 0.850] | 0.758 [0.746, 0.770] | 0.669 · 0.864 | 0.677 · 0.854 | 0.731 · 0.908 | 0.688 · 0.772 | 0.704 · 0.852 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.697 [0.682, 0.713] | 0.862 [0.855, 0.870] | 0.772 [0.762, 0.782] | 0.639 · 0.857 | 0.696 · 0.867 | 0.753 · 0.913 | 0.688 · 0.791 | 0.697 · 0.876 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.704 [0.694, 0.715] | 0.863 [0.856, 0.870] | 0.775 [0.766, 0.783] | 0.664 · 0.853 | 0.684 · 0.876 | 0.761 · 0.913 | 0.669 · 0.790 | 0.734 · 0.874 |
| **six-head small ResNet, SGD, UPGrad** | 0.695 [0.682, 0.708] | 0.846 [0.840, 0.852] | 0.760 [0.751, 0.769] | 0.672 · 0.827 | 0.700 · 0.880 | 0.735 · 0.906 | 0.667 · 0.766 | 0.714 · 0.871 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.534 · 0.597 | 0.494 · 0.956 | 0.499 · 0.351 | 0.514 · 0.708 |
| **six-head small ResNet, SGD, MGDA** | 0.478 · 0.516 | 0.498 · 0.960 | 0.531 · 0.450 | 0.514 · 0.672 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.494 · 0.571 | 0.494 · 0.975 | 0.521 · 0.441 | 0.551 · 0.731 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.486 · 0.551 | 0.498 · 0.951 | 0.530 · 0.417 | 0.468 · 0.715 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.514 · 0.559 | 0.584 · 0.948 | 0.519 · 0.490 | 0.489 · 0.700 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.564 | 0.492 · 0.976 | 0.533 · 0.468 | 0.524 · 0.730 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.508 · 0.597 | 0.496 · 0.975 | 0.531 · 0.465 | 0.499 · 0.714 |
| **six-head small ResNet, SGD, UPGrad** | 0.520 · 0.595 | 0.498 · 0.944 | 0.508 · 0.380 | 0.475 · 0.698 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.602 [0.585, 0.620] | 0.648 [0.632, 0.669] | 0.637 [0.626, 0.650] | 0.615 · 0.710 | 0.578 · 0.683 | 0.640 · 0.782 | 0.539 · 0.538 | 0.615 · 0.605 |
| **six-head small ResNet, SGD, MGDA** | 0.608 [0.595, 0.622] | 0.640 [0.625, 0.661] | 0.650 [0.638, 0.663] | 0.585 · 0.702 | 0.583 · 0.601 | 0.711 · 0.770 | 0.555 · 0.525 | 0.612 · 0.594 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.604 [0.586, 0.623] | 0.668 [0.650, 0.690] | 0.660 [0.644, 0.676] | 0.593 · 0.732 | 0.578 · 0.633 | 0.697 · 0.779 | 0.543 · 0.561 | 0.609 · 0.621 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.582 [0.565, 0.599] | 0.648 [0.632, 0.668] | 0.633 [0.618, 0.649] | 0.558 · 0.708 | 0.578 · 0.661 | 0.608 · 0.721 | 0.549 · 0.530 | 0.603 · 0.660 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.593 [0.575, 0.611] | 0.654 [0.633, 0.678] | 0.660 [0.644, 0.675] | 0.590 · 0.720 | 0.571 · 0.659 | 0.613 · 0.765 | 0.589 · 0.547 | 0.626 · 0.664 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.617 [0.599, 0.637] | 0.670 [0.651, 0.693] | 0.668 [0.654, 0.682] | 0.595 · 0.734 | 0.596 · 0.650 | 0.665 · 0.786 | 0.573 · 0.568 | 0.638 · 0.641 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.612 [0.599, 0.625] | 0.667 [0.652, 0.687] | 0.671 [0.658, 0.684] | 0.603 · 0.727 | 0.578 · 0.658 | 0.678 · 0.772 | 0.554 · 0.563 | 0.632 · 0.584 |
| **six-head small ResNet, SGD, UPGrad** | 0.597 [0.581, 0.613] | 0.651 [0.637, 0.668] | 0.647 [0.634, 0.661] | 0.593 · 0.719 | 0.608 · 0.672 | 0.619 · 0.786 | 0.555 · 0.526 | 0.627 · 0.602 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.534 · 0.597 | 0.499 · 0.351 | 0.514 · 0.708 |
| **six-head small ResNet, SGD, MGDA** | 0.478 · 0.516 | 0.531 · 0.450 | 0.514 · 0.672 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.494 · 0.571 | 0.521 · 0.441 | 0.551 · 0.731 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.486 · 0.551 | 0.530 · 0.417 | 0.468 · 0.715 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.514 · 0.559 | 0.519 · 0.490 | 0.489 · 0.700 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.564 | 0.533 · 0.468 | 0.524 · 0.730 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.508 · 0.597 | 0.531 · 0.465 | 0.499 · 0.714 |
| **six-head small ResNet, SGD, UPGrad** | 0.520 · 0.595 | 0.508 · 0.380 | 0.475 · 0.698 |
