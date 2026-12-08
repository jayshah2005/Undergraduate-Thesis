# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.912 [0.902, 0.923] | 0.971 [0.965, 0.977] | 0.987 [0.983, 0.990] | 0.670 · 0.747 | 0.985 · 1.000 | 0.990 · 1.000 | 0.960 · 0.976 | 0.955 · 1.000 |
| **six-head small ResNet, SGD, MGDA** | 0.889 [0.875, 0.903] | 0.931 [0.919, 0.941] | 0.967 [0.961, 0.972] | 0.715 · 0.730 | 0.925 · 0.983 | 0.965 · 0.990 | 0.905 · 0.937 | 0.935 · 0.971 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.824 [0.808, 0.841] | 0.901 [0.889, 0.913] | 0.948 [0.941, 0.955] | 0.655 · 0.601 | 0.945 · 0.997 | 0.975 · 0.995 | 0.785 · 0.962 | 0.760 · 0.911 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.840 [0.824, 0.856] | 0.879 [0.863, 0.895] | 0.931 [0.923, 0.939] | 0.460 · 0.533 | 0.940 · 0.994 | 0.990 · 0.999 | 0.920 · 0.958 | 0.890 · 0.976 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.860 [0.846, 0.874] | 0.931 [0.921, 0.941] | 0.967 [0.963, 0.972] | 0.485 · 0.577 | 0.915 · 0.980 | 0.990 · 0.996 | 0.975 · 0.980 | 0.935 · 0.992 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.832 [0.814, 0.848] | 0.898 [0.886, 0.911] | 0.944 [0.937, 0.951] | 0.580 · 0.623 | 0.890 · 0.947 | 0.990 · 0.991 | 0.815 · 0.941 | 0.885 · 0.980 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.838 [0.822, 0.854] | 0.903 [0.893, 0.914] | 0.948 [0.941, 0.954] | 0.640 · 0.610 | 0.905 · 0.985 | 0.980 · 0.994 | 0.815 · 0.957 | 0.850 · 0.964 |
| **six-head small ResNet, SGD, UPGrad** | 0.882 [0.869, 0.895] | 0.958 [0.950, 0.964] | 0.981 [0.978, 0.984] | 0.510 · 0.674 | 0.980 · 0.989 | 0.990 · 0.999 | 0.945 · 0.964 | 0.985 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.599 [0.584, 0.613] | 0.503 [0.478, 0.530] | 0.668 [0.654, 0.682] | 0.521 · 0.575 | 0.701 · 0.619 | 0.542 · 0.476 | 0.537 · 0.186 | 0.685 · 0.404 |
| **six-head small ResNet, SGD, MGDA** | 0.583 [0.564, 0.601] | 0.412 [0.396, 0.437] | 0.615 [0.599, 0.630] | 0.512 · 0.403 | 0.687 · 0.671 | 0.500 · 0.425 | 0.568 · 0.268 | 0.491 · 0.409 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.620 [0.603, 0.637] | 0.463 [0.444, 0.490] | 0.662 [0.649, 0.674] | 0.641 · 0.535 | 0.709 · 0.643 | 0.474 · 0.391 | 0.527 · 0.220 | 0.693 · 0.460 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.645 [0.632, 0.657] | 0.498 [0.481, 0.522] | 0.690 [0.676, 0.701] | 0.643 · 0.545 | 0.717 · 0.621 | 0.500 · 0.510 | 0.501 · 0.220 | 0.679 · 0.405 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.571 [0.550, 0.591] | 0.432 [0.407, 0.471] | 0.621 [0.601, 0.639] | 0.624 · 0.548 | 0.691 · 0.679 | 0.500 · 0.501 | 0.470 · 0.214 | 0.592 · 0.430 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.625 [0.608, 0.644] | 0.466 [0.443, 0.495] | 0.658 [0.640, 0.675] | 0.642 · 0.543 | 0.693 · 0.571 | 0.481 · 0.355 | 0.501 · 0.187 | 0.716 · 0.412 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.610 [0.592, 0.627] | 0.460 [0.440, 0.495] | 0.654 [0.638, 0.670] | 0.643 · 0.585 | 0.715 · 0.631 | 0.448 · 0.380 | 0.548 · 0.246 | 0.706 · 0.402 |
| **six-head small ResNet, SGD, UPGrad** | 0.614 [0.597, 0.631] | 0.507 [0.483, 0.533] | 0.673 [0.662, 0.683] | 0.627 · 0.586 | 0.701 · 0.664 | 0.490 · 0.386 | 0.526 · 0.223 | 0.704 · 0.400 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.507 · 0.479 | 0.449 · 0.569 | 0.515 · 0.109 |
| **six-head small ResNet, SGD, MGDA** | 0.576 · 0.530 | 0.500 · 0.505 | 0.514 · 0.160 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.561 · 0.459 | 0.435 · 0.501 | 0.500 · 0.117 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.598 · 0.497 | 0.538 · 0.529 | 0.482 · 0.113 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.511 · 0.457 | 0.425 · 0.474 | 0.469 · 0.097 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.504 · 0.406 | 0.496 · 0.524 | 0.530 · 0.109 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.482 · 0.488 | 0.450 · 0.478 | 0.497 · 0.143 |
| **six-head small ResNet, SGD, UPGrad** | 0.458 · 0.423 | 0.523 · 0.583 | 0.498 · 0.116 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.624 [0.608, 0.640] | 0.324 [0.312, 0.341] | 0.650 [0.633, 0.666] | 0.660 · 0.521 | 0.703 · 0.566 | 0.469 · 0.288 | 0.630 · 0.181 | 0.650 · 0.216 |
| **six-head small ResNet, SGD, MGDA** | 0.600 [0.582, 0.617] | 0.329 [0.316, 0.347] | 0.660 [0.643, 0.675] | 0.625 · 0.345 | 0.628 · 0.336 | 0.500 · 0.418 | 0.600 · 0.268 | 0.509 · 0.378 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.676 [0.660, 0.692] | 0.449 [0.429, 0.478] | 0.741 [0.730, 0.752] | 0.690 · 0.506 | 0.799 · 0.634 | 0.498 · 0.385 | 0.571 · 0.217 | 0.773 · 0.454 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.666 [0.653, 0.678] | 0.465 [0.446, 0.490] | 0.737 [0.725, 0.749] | 0.645 · 0.522 | 0.750 · 0.600 | 0.500 · 0.504 | 0.506 · 0.206 | 0.764 · 0.404 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.613 [0.592, 0.633] | 0.383 [0.358, 0.421] | 0.676 [0.658, 0.695] | 0.690 · 0.532 | 0.727 · 0.629 | 0.500 · 0.471 | 0.497 · 0.175 | 0.668 · 0.381 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.702 [0.685, 0.719] | 0.450 [0.427, 0.479] | 0.744 [0.731, 0.758] | 0.737 · 0.522 | 0.776 · 0.560 | 0.558 · 0.350 | 0.563 · 0.182 | 0.796 · 0.408 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.686 [0.670, 0.704] | 0.450 [0.428, 0.483] | 0.743 [0.731, 0.756] | 0.732 · 0.578 | 0.794 · 0.627 | 0.496 · 0.373 | 0.633 · 0.243 | 0.790 · 0.398 |
| **six-head small ResNet, SGD, UPGrad** | 0.668 [0.651, 0.684] | 0.485 [0.462, 0.510] | 0.744 [0.734, 0.753] | 0.684 · 0.580 | 0.791 · 0.657 | 0.526 · 0.373 | 0.581 · 0.222 | 0.740 · 0.368 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.507 · 0.479 | 0.795 · 0.016 | 0.449 · 0.569 | 0.515 · 0.109 |
| **six-head small ResNet, SGD, MGDA** | 0.576 · 0.530 | 0.402 · 0.004 | 0.500 · 0.505 | 0.514 · 0.160 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.561 · 0.459 | 0.490 · 0.005 | 0.435 · 0.501 | 0.500 · 0.117 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.598 · 0.497 | 0.416 · 0.004 | 0.538 · 0.529 | 0.482 · 0.113 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.511 · 0.457 | 0.402 · 0.006 | 0.425 · 0.474 | 0.469 · 0.097 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.504 · 0.406 | 0.486 · 0.005 | 0.496 · 0.524 | 0.530 · 0.109 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.482 · 0.488 | 0.490 · 0.005 | 0.450 · 0.478 | 0.497 · 0.143 |
| **six-head small ResNet, SGD, UPGrad** | 0.458 · 0.423 | 0.466 · 0.007 | 0.523 · 0.583 | 0.498 · 0.116 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.691 [0.678, 0.704] | 0.839 [0.831, 0.847] | 0.744 [0.733, 0.755] | 0.668 · 0.857 | 0.682 · 0.885 | 0.735 · 0.882 | 0.665 · 0.770 | 0.718 · 0.871 |
| **six-head small ResNet, SGD, MGDA** | 0.663 [0.652, 0.675] | 0.838 [0.831, 0.846] | 0.741 [0.730, 0.751] | 0.631 · 0.814 | 0.680 · 0.872 | 0.674 · 0.888 | 0.644 · 0.755 | 0.680 · 0.873 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.679 [0.667, 0.691] | 0.853 [0.844, 0.861] | 0.754 [0.745, 0.762] | 0.672 · 0.828 | 0.684 · 0.860 | 0.690 · 0.906 | 0.646 · 0.791 | 0.709 · 0.876 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.679 [0.663, 0.695] | 0.828 [0.818, 0.838] | 0.729 [0.715, 0.741] | 0.645 · 0.833 | 0.667 · 0.863 | 0.740 · 0.913 | 0.667 · 0.772 | 0.716 · 0.879 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.661 [0.643, 0.678] | 0.815 [0.803, 0.827] | 0.718 [0.701, 0.734] | 0.646 · 0.859 | 0.664 · 0.864 | 0.729 · 0.871 | 0.640 · 0.759 | 0.646 · 0.795 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.695 [0.680, 0.710] | 0.849 [0.839, 0.858] | 0.760 [0.750, 0.770] | 0.606 · 0.842 | 0.676 · 0.855 | 0.754 · 0.911 | 0.677 · 0.795 | 0.704 · 0.880 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.686 [0.673, 0.699] | 0.842 [0.835, 0.850] | 0.740 [0.729, 0.751] | 0.652 · 0.825 | 0.685 · 0.851 | 0.730 · 0.907 | 0.656 · 0.785 | 0.712 · 0.880 |
| **six-head small ResNet, SGD, UPGrad** | 0.687 [0.674, 0.700] | 0.850 [0.843, 0.857] | 0.755 [0.743, 0.766] | 0.679 · 0.888 | 0.685 · 0.871 | 0.716 · 0.910 | 0.656 · 0.770 | 0.718 · 0.865 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.499 · 0.550 | 0.498 · 0.944 | 0.510 · 0.345 | 0.488 · 0.688 |
| **six-head small ResNet, SGD, MGDA** | 0.504 · 0.547 | 0.494 · 0.964 | 0.513 · 0.405 | 0.436 · 0.679 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.477 · 0.516 | 0.496 · 0.982 | 0.517 · 0.403 | 0.472 · 0.705 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.500 · 0.535 | 0.533 · 0.949 | 0.530 · 0.407 | 0.475 · 0.667 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.486 · 0.502 | 0.570 · 0.951 | 0.526 · 0.413 | 0.481 · 0.721 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.568 | 0.494 · 0.960 | 0.545 · 0.452 | 0.542 · 0.734 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.475 · 0.532 | 0.498 · 0.966 | 0.533 · 0.408 | 0.480 · 0.709 |
| **six-head small ResNet, SGD, UPGrad** | 0.488 · 0.537 | 0.496 · 0.951 | 0.519 · 0.373 | 0.471 · 0.713 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.592 [0.576, 0.608] | 0.631 [0.612, 0.656] | 0.623 [0.606, 0.640] | 0.583 · 0.695 | 0.587 · 0.690 | 0.619 · 0.750 | 0.562 · 0.556 | 0.624 · 0.606 |
| **six-head small ResNet, SGD, MGDA** | 0.570 [0.556, 0.583] | 0.628 [0.614, 0.646] | 0.623 [0.608, 0.637] | 0.590 · 0.716 | 0.571 · 0.643 | 0.505 · 0.699 | 0.534 · 0.529 | 0.645 · 0.587 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.562 [0.547, 0.577] | 0.643 [0.628, 0.663] | 0.637 [0.624, 0.649] | 0.593 · 0.732 | 0.578 · 0.636 | 0.530 · 0.778 | 0.490 · 0.512 | 0.631 · 0.597 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.588 [0.568, 0.607] | 0.619 [0.599, 0.643] | 0.614 [0.598, 0.630] | 0.572 · 0.702 | 0.588 · 0.656 | 0.631 · 0.782 | 0.555 · 0.524 | 0.648 · 0.652 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.589 [0.570, 0.609] | 0.636 [0.611, 0.666] | 0.626 [0.606, 0.646] | 0.561 · 0.732 | 0.567 · 0.635 | 0.709 · 0.807 | 0.513 · 0.525 | 0.635 · 0.636 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.605 [0.587, 0.624] | 0.662 [0.646, 0.684] | 0.652 [0.638, 0.666] | 0.568 · 0.718 | 0.565 · 0.602 | 0.670 · 0.811 | 0.528 · 0.556 | 0.613 · 0.661 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.583 [0.567, 0.599] | 0.641 [0.627, 0.658] | 0.619 [0.602, 0.637] | 0.576 · 0.733 | 0.583 · 0.587 | 0.603 · 0.777 | 0.541 · 0.538 | 0.618 · 0.653 |
| **six-head small ResNet, SGD, UPGrad** | 0.583 [0.568, 0.599] | 0.649 [0.625, 0.675] | 0.633 [0.616, 0.651] | 0.596 · 0.749 | 0.583 · 0.627 | 0.588 · 0.780 | 0.548 · 0.513 | 0.624 · 0.566 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.499 · 0.550 | 0.510 · 0.345 | 0.488 · 0.688 |
| **six-head small ResNet, SGD, MGDA** | 0.504 · 0.547 | 0.513 · 0.405 | 0.436 · 0.679 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.477 · 0.516 | 0.517 · 0.403 | 0.472 · 0.705 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.500 · 0.535 | 0.530 · 0.407 | 0.475 · 0.667 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.486 · 0.502 | 0.526 · 0.413 | 0.481 · 0.721 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.568 | 0.545 · 0.452 | 0.542 · 0.734 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.475 · 0.532 | 0.533 · 0.408 | 0.480 · 0.709 |
| **six-head small ResNet, SGD, UPGrad** | 0.488 · 0.537 | 0.519 · 0.373 | 0.471 · 0.713 |
