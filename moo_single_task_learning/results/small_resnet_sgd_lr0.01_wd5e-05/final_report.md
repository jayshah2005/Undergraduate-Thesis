# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.01_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.888 [0.873, 0.903] | 0.970 [0.963, 0.976] | 0.988 [0.986, 0.990] | 0.610 · 0.737 | 0.975 · 0.995 | 0.990 · 0.999 | 0.955 · 0.980 | 0.910 · 0.998 |
| **six-head small ResNet, SGD, MGDA** | 0.852 [0.836, 0.867] | 0.888 [0.873, 0.904] | 0.939 [0.931, 0.946] | 0.575 · 0.674 | 0.940 · 0.970 | 0.965 · 0.996 | 0.880 · 0.947 | 0.900 · 0.988 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.865 [0.849, 0.880] | 0.927 [0.918, 0.937] | 0.969 [0.964, 0.973] | 0.625 · 0.607 | 0.970 · 0.999 | 0.975 · 0.998 | 0.850 · 0.924 | 0.905 · 0.964 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.884 [0.870, 0.898] | 0.895 [0.882, 0.909] | 0.944 [0.938, 0.950] | 0.580 · 0.549 | 0.965 · 0.988 | 0.980 · 0.998 | 0.950 · 0.976 | 0.945 · 0.997 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.868 [0.853, 0.883] | 0.949 [0.940, 0.957] | 0.975 [0.971, 0.979] | 0.565 · 0.652 | 0.920 · 0.996 | 0.990 · 1.000 | 0.945 · 0.972 | 0.920 · 0.997 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.840 [0.824, 0.855] | 0.913 [0.903, 0.923] | 0.956 [0.949, 0.962] | 0.555 · 0.608 | 0.950 · 0.993 | 1.000 · 1.000 | 0.860 · 0.958 | 0.835 · 0.939 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.851 [0.837, 0.866] | 0.918 [0.907, 0.928] | 0.959 [0.953, 0.965] | 0.625 · 0.608 | 0.955 · 0.998 | 0.985 · 0.991 | 0.820 · 0.912 | 0.870 · 0.987 |
| **six-head small ResNet, SGD, UPGrad** | 0.900 [0.888, 0.912] | 0.957 [0.950, 0.964] | 0.979 [0.975, 0.983] | 0.605 · 0.690 | 0.990 · 1.000 | 0.990 · 0.998 | 0.965 · 0.992 | 0.950 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.616 [0.603, 0.627] | 0.481 [0.458, 0.509] | 0.673 [0.658, 0.685] | 0.684 · 0.548 | 0.693 · 0.596 | 0.500 · 0.609 | 0.484 · 0.213 | 0.702 · 0.385 |
| **six-head small ResNet, SGD, MGDA** | 0.599 [0.584, 0.613] | 0.400 [0.387, 0.422] | 0.619 [0.604, 0.634] | 0.481 · 0.329 | 0.701 · 0.636 | 0.498 · 0.404 | 0.536 · 0.240 | 0.600 · 0.430 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.618 [0.599, 0.635] | 0.503 [0.482, 0.529] | 0.682 [0.667, 0.695] | 0.684 · 0.556 | 0.699 · 0.624 | 0.502 · 0.447 | 0.493 · 0.214 | 0.675 · 0.392 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.642 [0.625, 0.657] | 0.520 [0.495, 0.549] | 0.702 [0.687, 0.716] | 0.646 · 0.560 | 0.701 · 0.613 | 0.574 · 0.586 | 0.515 · 0.214 | 0.684 · 0.408 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.612 [0.592, 0.631] | 0.462 [0.438, 0.490] | 0.642 [0.624, 0.660] | 0.654 · 0.525 | 0.711 · 0.647 | 0.491 · 0.470 | 0.556 · 0.202 | 0.655 · 0.375 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.611 [0.601, 0.620] | 0.418 [0.401, 0.443] | 0.637 [0.624, 0.649] | 0.684 · 0.556 | 0.707 · 0.621 | 0.500 · 0.507 | 0.529 · 0.219 | 0.677 · 0.468 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.634 [0.614, 0.655] | 0.460 [0.445, 0.485] | 0.675 [0.657, 0.691] | 0.674 · 0.578 | 0.699 · 0.666 | 0.551 · 0.479 | 0.530 · 0.247 | 0.703 · 0.430 |
| **six-head small ResNet, SGD, UPGrad** | 0.641 [0.622, 0.659] | 0.501 [0.480, 0.527] | 0.692 [0.678, 0.706] | 0.672 · 0.579 | 0.709 · 0.600 | 0.535 · 0.484 | 0.515 · 0.243 | 0.697 · 0.413 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.532 · 0.453 | 0.427 · 0.532 | 0.496 · 0.094 |
| **six-head small ResNet, SGD, MGDA** | 0.603 · 0.521 | 0.472 · 0.547 | 0.522 · 0.142 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.505 · 0.477 | 0.424 · 0.554 | 0.500 · 0.106 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.601 · 0.545 | 0.433 · 0.546 | 0.491 · 0.095 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.507 · 0.380 | 0.434 · 0.529 | 0.496 · 0.116 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.385 | 0.419 · 0.496 | 0.500 · 0.143 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.503 | 0.468 · 0.479 | 0.498 · 0.125 |
| **six-head small ResNet, SGD, UPGrad** | 0.542 · 0.465 | 0.445 · 0.549 | 0.489 · 0.087 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.638 [0.624, 0.649] | 0.344 [0.333, 0.360] | 0.672 [0.658, 0.686] | 0.754 · 0.464 | 0.783 · 0.585 | 0.500 · 0.388 | 0.520 · 0.178 | 0.626 · 0.199 |
| **six-head small ResNet, SGD, MGDA** | 0.638 [0.624, 0.652] | 0.349 [0.337, 0.369] | 0.686 [0.672, 0.699] | 0.544 · 0.256 | 0.791 · 0.626 | 0.502 · 0.402 | 0.567 · 0.230 | 0.641 · 0.430 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.694 [0.676, 0.711] | 0.494 [0.473, 0.520] | 0.765 [0.753, 0.776] | 0.772 · 0.544 | 0.787 · 0.614 | 0.548 · 0.442 | 0.573 · 0.211 | 0.754 · 0.391 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.679 [0.662, 0.695] | 0.415 [0.396, 0.443] | 0.739 [0.724, 0.753] | 0.737 · 0.549 | 0.784 · 0.604 | 0.593 · 0.581 | 0.455 · 0.117 | 0.767 · 0.405 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.678 [0.660, 0.697] | 0.438 [0.412, 0.469] | 0.714 [0.698, 0.729] | 0.741 · 0.509 | 0.783 · 0.629 | 0.524 · 0.454 | 0.639 · 0.187 | 0.710 · 0.353 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.683 [0.673, 0.692] | 0.407 [0.390, 0.432] | 0.732 [0.721, 0.743] | 0.772 · 0.545 | 0.791 · 0.612 | 0.500 · 0.503 | 0.625 · 0.203 | 0.759 · 0.466 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.710 [0.690, 0.730] | 0.454 [0.438, 0.478] | 0.768 [0.756, 0.780] | 0.738 · 0.570 | 0.787 · 0.664 | 0.613 · 0.471 | 0.615 · 0.245 | 0.780 · 0.428 |
| **six-head small ResNet, SGD, UPGrad** | 0.661 [0.645, 0.678] | 0.343 [0.333, 0.358] | 0.684 [0.671, 0.698] | 0.754 · 0.563 | 0.670 · 0.390 | 0.602 · 0.480 | 0.578 · 0.232 | 0.629 · 0.216 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.532 · 0.453 | 0.359 · 0.013 | 0.427 · 0.532 | 0.496 · 0.094 |
| **six-head small ResNet, SGD, MGDA** | 0.603 · 0.521 | 0.440 · 0.004 | 0.472 · 0.547 | 0.522 · 0.142 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.505 · 0.477 | 0.498 · 0.006 | 0.424 · 0.554 | 0.500 · 0.106 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.601 · 0.545 | 0.420 · 0.005 | 0.433 · 0.546 | 0.491 · 0.095 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.507 · 0.380 | 0.478 · 0.006 | 0.434 · 0.529 | 0.496 · 0.116 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.385 | 0.496 · 0.004 | 0.419 · 0.496 | 0.500 · 0.143 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.503 | 0.486 · 0.013 | 0.468 · 0.479 | 0.498 · 0.125 |
| **six-head small ResNet, SGD, UPGrad** | 0.542 · 0.465 | 0.325 · 0.005 | 0.445 · 0.549 | 0.489 · 0.087 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.681 [0.665, 0.696] | 0.847 [0.840, 0.855] | 0.755 [0.743, 0.766] | 0.591 · 0.871 | 0.698 · 0.881 | 0.694 · 0.855 | 0.662 · 0.768 | 0.713 · 0.879 |
| **six-head small ResNet, SGD, MGDA** | 0.654 [0.638, 0.671] | 0.815 [0.803, 0.828] | 0.720 [0.706, 0.734] | 0.668 · 0.805 | 0.683 · 0.859 | 0.642 · 0.861 | 0.640 · 0.758 | 0.671 · 0.810 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.697 [0.682, 0.711] | 0.849 [0.841, 0.858] | 0.750 [0.739, 0.760] | 0.673 · 0.842 | 0.690 · 0.863 | 0.755 · 0.903 | 0.685 · 0.811 | 0.689 · 0.844 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.670 [0.653, 0.687] | 0.836 [0.827, 0.845] | 0.734 [0.720, 0.746] | 0.642 · 0.842 | 0.688 · 0.863 | 0.686 · 0.875 | 0.679 · 0.778 | 0.695 · 0.877 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.665 [0.652, 0.679] | 0.830 [0.821, 0.839] | 0.735 [0.723, 0.747] | 0.653 · 0.851 | 0.683 · 0.856 | 0.630 · 0.869 | 0.648 · 0.777 | 0.699 · 0.850 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.691 [0.678, 0.704] | 0.855 [0.848, 0.862] | 0.762 [0.753, 0.772] | 0.666 · 0.835 | 0.684 · 0.859 | 0.734 · 0.904 | 0.662 · 0.790 | 0.716 · 0.885 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.695 [0.682, 0.708] | 0.853 [0.846, 0.860] | 0.756 [0.748, 0.765] | 0.656 · 0.858 | 0.677 · 0.867 | 0.772 · 0.902 | 0.652 · 0.796 | 0.728 · 0.880 |
| **six-head small ResNet, SGD, UPGrad** | 0.701 [0.688, 0.714] | 0.862 [0.857, 0.867] | 0.772 [0.764, 0.780] | 0.668 · 0.870 | 0.692 · 0.866 | 0.731 · 0.910 | 0.688 · 0.791 | 0.737 · 0.883 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.527 · 0.622 | 0.547 · 0.948 | 0.513 · 0.419 | 0.482 · 0.688 |
| **six-head small ResNet, SGD, MGDA** | 0.474 · 0.515 | 0.590 · 0.955 | 0.496 · 0.347 | 0.485 · 0.697 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.485 · 0.521 | 0.590 · 0.976 | 0.502 · 0.342 | 0.568 · 0.702 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.480 · 0.533 | 0.494 · 0.959 | 0.518 · 0.383 | 0.506 · 0.668 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.472 · 0.529 | 0.537 · 0.943 | 0.544 · 0.432 | 0.483 · 0.697 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.500 · 0.552 | 0.488 · 0.971 | 0.528 · 0.427 | 0.483 · 0.691 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.488 · 0.529 | 0.492 · 0.968 | 0.506 · 0.388 | 0.530 · 0.705 |
| **six-head small ResNet, SGD, UPGrad** | 0.508 · 0.562 | 0.498 · 0.966 | 0.508 · 0.445 | 0.508 · 0.711 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.572 [0.553, 0.592] | 0.638 [0.616, 0.667] | 0.637 [0.619, 0.655] | 0.552 · 0.707 | 0.571 · 0.662 | 0.542 · 0.724 | 0.517 · 0.517 | 0.617 · 0.611 |
| **six-head small ResNet, SGD, MGDA** | 0.575 [0.556, 0.594] | 0.617 [0.599, 0.641] | 0.607 [0.590, 0.626] | 0.593 · 0.703 | 0.578 · 0.611 | 0.574 · 0.634 | 0.529 · 0.496 | 0.651 · 0.599 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.590 [0.574, 0.608] | 0.641 [0.623, 0.665] | 0.637 [0.624, 0.652] | 0.594 · 0.739 | 0.591 · 0.619 | 0.656 · 0.766 | 0.521 · 0.567 | 0.601 · 0.622 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.573 [0.552, 0.593] | 0.610 [0.588, 0.639] | 0.608 [0.589, 0.628] | 0.529 · 0.684 | 0.584 · 0.619 | 0.622 · 0.688 | 0.559 · 0.531 | 0.632 · 0.648 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.565 [0.550, 0.581] | 0.623 [0.602, 0.650] | 0.618 [0.601, 0.635] | 0.587 · 0.710 | 0.578 · 0.640 | 0.525 · 0.637 | 0.501 · 0.553 | 0.618 · 0.635 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.595 [0.578, 0.612] | 0.650 [0.634, 0.672] | 0.655 [0.641, 0.669] | 0.610 · 0.726 | 0.578 · 0.620 | 0.614 · 0.731 | 0.555 · 0.554 | 0.626 · 0.631 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.595 [0.581, 0.610] | 0.647 [0.629, 0.669] | 0.645 [0.633, 0.657] | 0.576 · 0.722 | 0.571 · 0.642 | 0.691 · 0.809 | 0.488 · 0.512 | 0.671 · 0.617 |
| **six-head small ResNet, SGD, UPGrad** | 0.602 [0.586, 0.617] | 0.663 [0.645, 0.684] | 0.661 [0.649, 0.674] | 0.588 · 0.741 | 0.590 · 0.628 | 0.613 · 0.780 | 0.574 · 0.546 | 0.663 · 0.636 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.527 · 0.622 | 0.513 · 0.419 | 0.482 · 0.688 |
| **six-head small ResNet, SGD, MGDA** | 0.474 · 0.515 | 0.496 · 0.347 | 0.485 · 0.697 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.485 · 0.521 | 0.502 · 0.342 | 0.568 · 0.702 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.480 · 0.533 | 0.518 · 0.383 | 0.506 · 0.668 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.472 · 0.529 | 0.544 · 0.432 | 0.483 · 0.697 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.500 · 0.552 | 0.528 · 0.427 | 0.483 · 0.691 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.488 · 0.529 | 0.506 · 0.388 | 0.530 · 0.705 |
| **six-head small ResNet, SGD, UPGrad** | 0.508 · 0.562 | 0.508 · 0.445 | 0.508 · 0.711 |
