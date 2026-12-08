# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.01_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5
- six-head small ResNet, SGD, MGDA-GN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 2; seeds 0–4 on folds 3, 4, 5
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.902 [0.888, 0.916] | 0.959 [0.951, 0.966] | 0.982 [0.978, 0.985] | 0.675 · 0.700 | 0.970 · 0.996 | 0.985 · 0.999 | 0.925 · 0.957 | 0.955 · 0.999 |
| **six-head small ResNet, SGD, MGDA** | 0.872 [0.857, 0.886] | 0.892 [0.878, 0.906] | 0.951 [0.944, 0.957] | 0.605 · 0.641 | 0.915 · 0.981 | 0.990 · 0.999 | 0.880 · 0.894 | 0.970 · 0.997 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.891 [0.879, 0.903] | 0.940 [0.931, 0.949] | 0.972 [0.967, 0.976] | 0.630 · 0.606 | 0.980 · 0.998 | 0.975 · 0.995 | 0.990 · 0.999 | 0.880 · 0.986 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.851 [0.837, 0.866] | 0.918 [0.908, 0.929] | 0.947 [0.941, 0.953] | 0.460 · 0.596 | 0.990 · 0.997 | 0.995 · 1.000 | 0.920 · 0.970 | 0.890 · 0.984 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.885 [0.873, 0.897] | 0.951 [0.944, 0.957] | 0.974 [0.970, 0.978] | 0.545 · 0.598 | 0.930 · 0.990 | 0.995 · 1.000 | 0.965 · 0.986 | 0.990 · 0.999 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.898 [0.887, 0.909] | 0.951 [0.946, 0.957] | 0.978 [0.975, 0.981] | 0.575 · 0.605 | 0.980 · 0.999 | 0.990 · 1.000 | 0.985 · 0.999 | 0.960 · 1.000 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.896 [0.883, 0.909] | 0.946 [0.939, 0.952] | 0.975 [0.972, 0.979] | 0.625 · 0.605 | 0.970 · 0.996 | 0.985 · 0.999 | 0.975 · 0.997 | 0.925 · 0.988 |
| **six-head small ResNet, SGD, UPGrad** | 0.878 [0.863, 0.891] | 0.890 [0.875, 0.907] | 0.960 [0.953, 0.966] | 0.585 · 0.634 | 0.950 · 0.993 | 0.990 · 0.998 | 0.940 · 0.978 | 0.925 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.625 [0.608, 0.642] | 0.507 [0.488, 0.529] | 0.677 [0.663, 0.691] | 0.664 · 0.560 | 0.701 · 0.632 | 0.535 · 0.484 | 0.526 · 0.207 | 0.690 · 0.380 |
| **six-head small ResNet, SGD, MGDA** | 0.615 [0.597, 0.633] | 0.490 [0.469, 0.514] | 0.657 [0.638, 0.673] | 0.524 · 0.495 | 0.686 · 0.635 | 0.500 · 0.417 | 0.529 · 0.242 | 0.690 · 0.430 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.631 [0.615, 0.647] | 0.494 [0.468, 0.531] | 0.678 [0.661, 0.694] | 0.684 · 0.599 | 0.699 · 0.615 | 0.512 · 0.445 | 0.546 · 0.200 | 0.719 · 0.405 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.628 [0.616, 0.640] | 0.511 [0.490, 0.538] | 0.696 [0.686, 0.706] | 0.674 · 0.572 | 0.699 · 0.638 | 0.500 · 0.629 | 0.589 · 0.259 | 0.699 · 0.404 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.631 [0.611, 0.652] | 0.491 [0.469, 0.523] | 0.688 [0.673, 0.703] | 0.664 · 0.542 | 0.701 · 0.661 | 0.532 · 0.472 | 0.533 · 0.280 | 0.713 · 0.466 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.604 [0.590, 0.618] | 0.495 [0.478, 0.520] | 0.676 [0.664, 0.687] | 0.587 · 0.518 | 0.701 · 0.591 | 0.485 · 0.444 | 0.562 · 0.335 | 0.695 · 0.438 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.659 [0.637, 0.681] | 0.504 [0.479, 0.539] | 0.702 [0.684, 0.722] | 0.671 · 0.568 | 0.701 · 0.560 | 0.565 · 0.478 | 0.595 · 0.309 | 0.703 · 0.462 |
| **six-head small ResNet, SGD, UPGrad** | 0.616 [0.597, 0.635] | 0.466 [0.443, 0.498] | 0.653 [0.634, 0.671] | 0.666 · 0.542 | 0.693 · 0.633 | 0.562 · 0.517 | 0.537 · 0.310 | 0.650 · 0.385 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.507 · 0.480 | 0.433 · 0.560 | 0.557 · 0.143 |
| **six-head small ResNet, SGD, MGDA** | 0.565 · 0.507 | 0.534 · 0.565 | 0.514 · 0.185 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.498 · 0.480 | 0.447 · 0.548 | 0.549 · 0.130 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.544 · 0.449 | 0.447 · 0.566 | 0.510 · 0.153 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.502 · 0.516 | 0.463 · 0.508 | 0.547 · 0.165 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.499 · 0.505 | 0.450 · 0.539 | 0.511 · 0.108 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.531 · 0.536 | 0.496 · 0.526 | 0.544 · 0.130 |
| **six-head small ResNet, SGD, UPGrad** | 0.484 · 0.406 | 0.437 · 0.531 | 0.480 · 0.094 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.703 [0.687, 0.719] | 0.495 [0.475, 0.518] | 0.755 [0.743, 0.767] | 0.771 · 0.553 | 0.784 · 0.620 | 0.561 · 0.480 | 0.612 · 0.205 | 0.775 · 0.378 |
| **six-head small ResNet, SGD, MGDA** | 0.669 [0.651, 0.686] | 0.462 [0.440, 0.488] | 0.724 [0.708, 0.740] | 0.629 · 0.445 | 0.769 · 0.617 | 0.500 · 0.415 | 0.552 · 0.234 | 0.775 · 0.427 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.688 [0.672, 0.704] | 0.474 [0.448, 0.512] | 0.742 [0.729, 0.755] | 0.778 · 0.588 | 0.787 · 0.603 | 0.564 · 0.438 | 0.636 · 0.188 | 0.685 · 0.363 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.672 [0.660, 0.684] | 0.475 [0.454, 0.501] | 0.747 [0.735, 0.758] | 0.725 · 0.542 | 0.776 · 0.621 | 0.500 · 0.624 | 0.662 · 0.252 | 0.718 · 0.371 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.668 [0.647, 0.688] | 0.398 [0.378, 0.427] | 0.709 [0.693, 0.724] | 0.753 · 0.525 | 0.659 · 0.415 | 0.571 · 0.461 | 0.612 · 0.263 | 0.724 · 0.425 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.676 [0.662, 0.688] | 0.473 [0.454, 0.498] | 0.736 [0.725, 0.747] | 0.679 · 0.484 | 0.791 · 0.576 | 0.496 · 0.439 | 0.648 · 0.319 | 0.778 · 0.433 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.729 [0.708, 0.750] | 0.489 [0.465, 0.523] | 0.764 [0.749, 0.779] | 0.770 · 0.561 | 0.791 · 0.547 | 0.634 · 0.470 | 0.655 · 0.295 | 0.748 · 0.449 |
| **six-head small ResNet, SGD, UPGrad** | 0.669 [0.651, 0.686] | 0.376 [0.360, 0.398] | 0.705 [0.690, 0.719] | 0.752 · 0.536 | 0.783 · 0.630 | 0.603 · 0.513 | 0.630 · 0.305 | 0.604 · 0.204 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.507 · 0.480 | 0.494 · 0.005 | 0.433 · 0.560 | 0.557 · 0.143 |
| **six-head small ResNet, SGD, MGDA** | 0.565 · 0.507 | 0.470 · 0.005 | 0.534 · 0.565 | 0.514 · 0.185 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.498 · 0.480 | 0.428 · 0.005 | 0.447 · 0.548 | 0.549 · 0.130 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.544 · 0.449 | 0.424 · 0.005 | 0.447 · 0.566 | 0.510 · 0.153 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.502 · 0.516 | 0.378 · 0.006 | 0.463 · 0.508 | 0.547 · 0.165 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.499 · 0.505 | 0.476 · 0.004 | 0.450 · 0.539 | 0.511 · 0.108 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.531 · 0.536 | 0.478 · 0.005 | 0.496 · 0.526 | 0.544 · 0.130 |
| **six-head small ResNet, SGD, UPGrad** | 0.484 · 0.406 | 0.406 · 0.004 | 0.437 · 0.531 | 0.480 · 0.094 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.678 [0.663, 0.693] | 0.844 [0.837, 0.852] | 0.752 [0.741, 0.763] | 0.634 · 0.838 | 0.696 · 0.882 | 0.697 · 0.907 | 0.663 · 0.771 | 0.705 · 0.881 |
| **six-head small ResNet, SGD, MGDA** | 0.662 [0.647, 0.676] | 0.829 [0.819, 0.840] | 0.734 [0.722, 0.747] | 0.596 · 0.828 | 0.624 · 0.836 | 0.760 · 0.908 | 0.642 · 0.767 | 0.689 · 0.870 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.694 [0.683, 0.706] | 0.849 [0.841, 0.856] | 0.753 [0.744, 0.761] | 0.670 · 0.814 | 0.684 · 0.866 | 0.738 · 0.898 | 0.679 · 0.802 | 0.688 · 0.852 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.699 [0.687, 0.711] | 0.847 [0.840, 0.856] | 0.753 [0.743, 0.763] | 0.662 · 0.804 | 0.672 · 0.860 | 0.761 · 0.891 | 0.671 · 0.794 | 0.714 · 0.883 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.680 [0.665, 0.693] | 0.837 [0.827, 0.847] | 0.740 [0.729, 0.751] | 0.656 · 0.836 | 0.684 · 0.848 | 0.726 · 0.900 | 0.671 · 0.780 | 0.673 · 0.859 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.696 [0.684, 0.709] | 0.850 [0.841, 0.860] | 0.756 [0.747, 0.766] | 0.661 · 0.830 | 0.685 · 0.856 | 0.768 · 0.916 | 0.671 · 0.799 | 0.708 · 0.880 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.688 [0.678, 0.697] | 0.852 [0.843, 0.861] | 0.760 [0.751, 0.769] | 0.666 · 0.850 | 0.687 · 0.857 | 0.769 · 0.911 | 0.669 · 0.819 | 0.677 · 0.868 |
| **six-head small ResNet, SGD, UPGrad** | 0.681 [0.667, 0.696] | 0.849 [0.842, 0.857] | 0.762 [0.750, 0.772] | 0.644 · 0.876 | 0.684 · 0.877 | 0.711 · 0.901 | 0.688 · 0.781 | 0.688 · 0.881 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.477 · 0.510 | 0.490 · 0.953 | 0.509 · 0.390 | 0.500 · 0.710 |
| **six-head small ResNet, SGD, MGDA** | 0.471 · 0.523 | 0.496 · 0.953 | 0.509 · 0.372 | 0.488 · 0.642 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.489 · 0.551 | 0.496 · 0.969 | 0.508 · 0.360 | 0.515 · 0.704 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.490 · 0.568 | 0.537 · 0.967 | 0.539 · 0.491 | 0.541 · 0.715 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.495 · 0.599 | 0.547 · 0.955 | 0.485 · 0.351 | 0.491 · 0.680 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.476 · 0.532 | 0.500 · 0.969 | 0.527 · 0.424 | 0.513 · 0.692 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.457 · 0.537 | 0.553 · 0.970 | 0.525 · 0.418 | 0.504 · 0.689 |
| **six-head small ResNet, SGD, UPGrad** | 0.466 · 0.528 | 0.498 · 0.941 | 0.530 · 0.420 | 0.491 · 0.734 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.570 [0.552, 0.588] | 0.639 [0.624, 0.658] | 0.636 [0.620, 0.652] | 0.557 · 0.703 | 0.582 · 0.686 | 0.543 · 0.770 | 0.553 · 0.522 | 0.624 · 0.640 |
| **six-head small ResNet, SGD, MGDA** | 0.589 [0.572, 0.608] | 0.609 [0.590, 0.635] | 0.619 [0.602, 0.635] | 0.534 · 0.697 | 0.587 · 0.578 | 0.667 · 0.762 | 0.529 · 0.541 | 0.638 · 0.638 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.578 [0.563, 0.592] | 0.643 [0.630, 0.660] | 0.637 [0.624, 0.650] | 0.592 · 0.745 | 0.578 · 0.604 | 0.615 · 0.741 | 0.568 · 0.531 | 0.504 · 0.522 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.600 [0.586, 0.616] | 0.653 [0.640, 0.672] | 0.645 [0.631, 0.659] | 0.597 · 0.703 | 0.565 · 0.646 | 0.672 · 0.743 | 0.521 · 0.575 | 0.627 · 0.646 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.573 [0.556, 0.589] | 0.628 [0.611, 0.649] | 0.623 [0.608, 0.639] | 0.579 · 0.721 | 0.577 · 0.618 | 0.597 · 0.778 | 0.553 · 0.550 | 0.573 · 0.595 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.602 [0.588, 0.617] | 0.644 [0.629, 0.664] | 0.642 [0.627, 0.657] | 0.580 · 0.712 | 0.583 · 0.614 | 0.680 · 0.809 | 0.554 · 0.536 | 0.633 · 0.602 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.599 [0.588, 0.610] | 0.648 [0.630, 0.669] | 0.653 [0.641, 0.665] | 0.589 · 0.734 | 0.571 · 0.641 | 0.690 · 0.772 | 0.562 · 0.546 | 0.626 · 0.617 |
| **six-head small ResNet, SGD, UPGrad** | 0.581 [0.563, 0.598] | 0.656 [0.636, 0.680] | 0.647 [0.630, 0.664] | 0.573 · 0.728 | 0.578 · 0.673 | 0.577 · 0.790 | 0.574 · 0.544 | 0.616 · 0.649 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.477 · 0.510 | 0.509 · 0.390 | 0.500 · 0.710 |
| **six-head small ResNet, SGD, MGDA** | 0.471 · 0.523 | 0.509 · 0.372 | 0.488 · 0.642 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.489 · 0.551 | 0.508 · 0.360 | 0.515 · 0.704 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.490 · 0.568 | 0.539 · 0.491 | 0.541 · 0.715 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.495 · 0.599 | 0.485 · 0.351 | 0.491 · 0.680 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.476 · 0.532 | 0.527 · 0.424 | 0.513 · 0.692 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.457 · 0.537 | 0.525 · 0.418 | 0.504 · 0.689 |
| **six-head small ResNet, SGD, UPGrad** | 0.466 · 0.528 | 0.530 · 0.420 | 0.491 · 0.734 |
