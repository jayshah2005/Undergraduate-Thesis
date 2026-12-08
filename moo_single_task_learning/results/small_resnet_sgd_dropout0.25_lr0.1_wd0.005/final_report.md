# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 2, 4, 5; seeds 0–4 on folds 1, 3
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.573 [0.557, 0.589] | 0.636 [0.623, 0.653] | 0.838 [0.830, 0.847] | 0.490 · 0.582 | 0.635 · 0.721 | 0.585 · 0.744 | 0.500 · 0.551 | 0.655 · 0.677 |
| **six-head small ResNet, SGD, MGDA** | 0.771 [0.751, 0.791] | 0.846 [0.830, 0.861] | 0.933 [0.925, 0.941] | 0.650 · 0.727 | 0.705 · 0.905 | 0.975 · 0.992 | 0.850 · 0.941 | 0.675 · 0.865 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.807 [0.789, 0.825] | 0.804 [0.785, 0.824] | 0.908 [0.898, 0.918] | 0.685 · 0.722 | 0.890 · 0.947 | 0.935 · 0.978 | 0.755 · 0.887 | 0.770 · 0.760 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.794 [0.776, 0.813] | 0.868 [0.853, 0.883] | 0.918 [0.909, 0.927] | 0.555 · 0.685 | 0.850 · 0.930 | 0.965 · 0.996 | 0.840 · 0.944 | 0.760 · 0.967 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.830 [0.812, 0.847] | 0.901 [0.887, 0.915] | 0.955 [0.948, 0.962] | 0.610 · 0.701 | 0.780 · 0.944 | 0.975 · 0.997 | 0.885 · 0.947 | 0.900 · 0.969 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.799 [0.783, 0.815] | 0.843 [0.828, 0.859] | 0.922 [0.914, 0.930] | 0.600 · 0.750 | 0.885 · 0.952 | 0.975 · 0.994 | 0.735 · 0.829 | 0.800 · 0.879 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.809 [0.791, 0.826] | 0.888 [0.874, 0.903] | 0.942 [0.935, 0.949] | 0.605 · 0.715 | 0.885 · 0.984 | 0.990 · 0.998 | 0.745 · 0.985 | 0.820 · 0.977 |
| **six-head small ResNet, SGD, UPGrad** | 0.799 [0.778, 0.819] | 0.836 [0.818, 0.858] | 0.933 [0.924, 0.942] | 0.590 · 0.687 | 0.820 · 0.952 | 0.910 · 0.978 | 0.880 · 0.925 | 0.795 · 0.881 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.555 [0.546, 0.564] | 0.439 [0.420, 0.463] | 0.567 [0.556, 0.578] | 0.528 · 0.453 | 0.606 · 0.552 | 0.500 · 0.373 | 0.500 · 0.180 | 0.505 · 0.298 |
| **six-head small ResNet, SGD, MGDA** | 0.562 [0.542, 0.584] | 0.374 [0.358, 0.400] | 0.567 [0.549, 0.585] | 0.615 · 0.480 | 0.670 · 0.599 | 0.461 · 0.431 | 0.580 · 0.233 | 0.517 · 0.417 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.624 [0.604, 0.644] | 0.467 [0.445, 0.497] | 0.637 [0.619, 0.654] | 0.651 · 0.544 | 0.695 · 0.601 | 0.569 · 0.522 | 0.530 · 0.238 | 0.556 · 0.333 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.590 [0.577, 0.603] | 0.438 [0.418, 0.466] | 0.599 [0.582, 0.616] | 0.500 · 0.457 | 0.695 · 0.625 | 0.500 · 0.441 | 0.488 · 0.233 | 0.704 · 0.439 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.540 [0.521, 0.558] | 0.447 [0.423, 0.476] | 0.591 [0.573, 0.609] | 0.520 · 0.509 | 0.593 · 0.647 | 0.500 · 0.550 | 0.548 · 0.283 | 0.541 · 0.400 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.624 [0.602, 0.646] | 0.479 [0.459, 0.505] | 0.653 [0.637, 0.671] | 0.651 · 0.533 | 0.670 · 0.642 | 0.542 · 0.570 | 0.549 · 0.295 | 0.682 · 0.469 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.604 [0.584, 0.623] | 0.486 [0.458, 0.518] | 0.662 [0.643, 0.679] | 0.705 · 0.611 | 0.634 · 0.611 | 0.500 · 0.520 | 0.541 · 0.310 | 0.658 · 0.508 |
| **six-head small ResNet, SGD, UPGrad** | 0.585 [0.567, 0.602] | 0.449 [0.431, 0.478] | 0.615 [0.602, 0.628] | 0.557 · 0.519 | 0.672 · 0.645 | 0.500 · 0.376 | 0.557 · 0.263 | 0.566 · 0.405 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.560 · 0.497 | 0.542 · 0.549 | 0.426 · 0.108 |
| **six-head small ResNet, SGD, MGDA** | 0.471 · 0.354 | 0.480 · 0.440 | 0.430 · 0.091 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.587 · 0.477 | 0.484 · 0.519 | 0.462 · 0.096 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.587 · 0.525 | 0.427 · 0.522 | 0.569 · 0.136 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.532 · 0.477 | 0.426 · 0.527 | 0.458 · 0.093 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.533 · 0.483 | 0.467 · 0.532 | 0.563 · 0.121 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.476 · 0.509 | 0.472 · 0.517 | 0.570 · 0.183 |
| **six-head small ResNet, SGD, UPGrad** | 0.491 · 0.479 | 0.515 · 0.492 | 0.498 · 0.108 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.564 [0.554, 0.575] | 0.330 [0.314, 0.354] | 0.574 [0.562, 0.585] | 0.619 · 0.416 | 0.492 · 0.358 | 0.500 · 0.285 | 0.500 · 0.131 | 0.587 · 0.233 |
| **six-head small ResNet, SGD, MGDA** | 0.629 [0.609, 0.650] | 0.347 [0.331, 0.373] | 0.656 [0.641, 0.672] | 0.696 · 0.452 | 0.727 · 0.575 | 0.501 · 0.426 | 0.650 · 0.232 | 0.598 · 0.412 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.629 [0.608, 0.648] | 0.359 [0.343, 0.385] | 0.646 [0.630, 0.662] | 0.684 · 0.513 | 0.758 · 0.591 | 0.566 · 0.392 | 0.568 · 0.236 | 0.465 · 0.174 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.616 [0.602, 0.629] | 0.380 [0.355, 0.408] | 0.632 [0.616, 0.649] | 0.573 · 0.430 | 0.695 · 0.554 | 0.500 · 0.437 | 0.480 · 0.198 | 0.785 · 0.436 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.562 [0.543, 0.580] | 0.384 [0.359, 0.417] | 0.627 [0.609, 0.643] | 0.625 · 0.484 | 0.530 · 0.502 | 0.500 · 0.544 | 0.601 · 0.279 | 0.553 · 0.382 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.678 [0.657, 0.699] | 0.448 [0.427, 0.475] | 0.706 [0.690, 0.722] | 0.743 · 0.511 | 0.740 · 0.627 | 0.554 · 0.435 | 0.620 · 0.285 | 0.708 · 0.440 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.667 [0.648, 0.685] | 0.468 [0.439, 0.501] | 0.735 [0.719, 0.750] | 0.795 · 0.610 | 0.711 · 0.607 | 0.500 · 0.515 | 0.618 · 0.295 | 0.724 · 0.498 |
| **six-head small ResNet, SGD, UPGrad** | 0.604 [0.585, 0.622] | 0.362 [0.343, 0.388] | 0.634 [0.620, 0.648] | 0.659 · 0.483 | 0.742 · 0.629 | 0.500 · 0.375 | 0.570 · 0.169 | 0.505 · 0.269 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.560 · 0.497 | 0.323 · 0.005 | 0.542 · 0.549 | 0.426 · 0.108 |
| **six-head small ResNet, SGD, MGDA** | 0.471 · 0.354 | 0.428 · 0.004 | 0.480 · 0.440 | 0.430 · 0.091 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.587 · 0.477 | 0.347 · 0.008 | 0.484 · 0.519 | 0.462 · 0.096 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.587 · 0.525 | 0.327 · 0.005 | 0.427 · 0.522 | 0.569 · 0.136 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.532 · 0.477 | 0.345 · 0.004 | 0.426 · 0.527 | 0.458 · 0.093 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.533 · 0.483 | 0.454 · 0.008 | 0.467 · 0.532 | 0.563 · 0.121 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.476 · 0.509 | 0.498 · 0.004 | 0.472 · 0.517 | 0.570 · 0.183 |
| **six-head small ResNet, SGD, UPGrad** | 0.491 · 0.479 | 0.331 · 0.005 | 0.515 · 0.492 | 0.498 · 0.108 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.582 [0.565, 0.598] | 0.779 [0.765, 0.793] | 0.652 [0.636, 0.668] | 0.660 · 0.845 | 0.669 · 0.860 | 0.668 · 0.879 | 0.477 · 0.595 | 0.500 · 0.782 |
| **six-head small ResNet, SGD, MGDA** | 0.655 [0.640, 0.669] | 0.805 [0.793, 0.818] | 0.712 [0.698, 0.727] | 0.648 · 0.872 | 0.689 · 0.841 | 0.707 · 0.882 | 0.623 · 0.758 | 0.603 · 0.754 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.623 [0.607, 0.639] | 0.821 [0.811, 0.830] | 0.695 [0.681, 0.708] | 0.641 · 0.883 | 0.697 · 0.864 | 0.676 · 0.876 | 0.637 · 0.745 | 0.522 · 0.848 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.685 [0.670, 0.702] | 0.831 [0.818, 0.845] | 0.737 [0.723, 0.752] | 0.626 · 0.854 | 0.654 · 0.850 | 0.755 · 0.911 | 0.650 · 0.759 | 0.730 · 0.834 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.676 [0.662, 0.690] | 0.838 [0.830, 0.846] | 0.740 [0.726, 0.752] | 0.668 · 0.887 | 0.692 · 0.854 | 0.694 · 0.897 | 0.656 · 0.775 | 0.689 · 0.860 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.659 [0.643, 0.674] | 0.812 [0.801, 0.824] | 0.720 [0.706, 0.734] | 0.605 · 0.782 | 0.631 · 0.859 | 0.711 · 0.911 | 0.640 · 0.802 | 0.699 · 0.759 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.629 [0.613, 0.646] | 0.803 [0.793, 0.813] | 0.693 [0.680, 0.704] | 0.662 · 0.886 | 0.629 · 0.837 | 0.667 · 0.885 | 0.627 · 0.740 | 0.627 · 0.801 |
| **six-head small ResNet, SGD, UPGrad** | 0.666 [0.650, 0.682] | 0.827 [0.820, 0.837] | 0.734 [0.720, 0.747] | 0.629 · 0.883 | 0.624 · 0.851 | 0.717 · 0.896 | 0.677 · 0.768 | 0.657 · 0.874 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.482 · 0.525 | 0.633 · 0.984 | 0.492 · 0.372 | 0.526 · 0.717 |
| **six-head small ResNet, SGD, MGDA** | 0.485 · 0.531 | 0.487 · 0.964 | 0.546 · 0.464 | 0.511 · 0.682 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.501 · 0.527 | 0.514 · 0.973 | 0.444 · 0.325 | 0.528 · 0.712 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.517 · 0.570 | 0.529 · 0.965 | 0.548 · 0.455 | 0.532 · 0.695 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.489 · 0.529 | 0.545 · 0.961 | 0.532 · 0.430 | 0.501 · 0.717 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.515 · 0.541 | 0.492 · 0.966 | 0.516 · 0.435 | 0.449 · 0.654 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.463 · 0.519 | 0.537 · 0.951 | 0.464 · 0.319 | 0.436 · 0.675 |
| **six-head small ResNet, SGD, UPGrad** | 0.525 · 0.594 | 0.488 · 0.941 | 0.524 · 0.396 | 0.527 · 0.706 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.515 [0.495, 0.536] | 0.559 [0.539, 0.587] | 0.568 [0.550, 0.586] | 0.613 · 0.705 | 0.511 · 0.623 | 0.556 · 0.707 | 0.496 · 0.505 | 0.500 · 0.411 |
| **six-head small ResNet, SGD, MGDA** | 0.575 [0.559, 0.590] | 0.615 [0.596, 0.639] | 0.617 [0.597, 0.636] | 0.583 · 0.723 | 0.595 · 0.598 | 0.571 · 0.705 | 0.500 · 0.502 | 0.639 · 0.606 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.544 [0.526, 0.563] | 0.594 [0.572, 0.619] | 0.566 [0.550, 0.584] | 0.539 · 0.746 | 0.617 · 0.658 | 0.626 · 0.684 | 0.522 · 0.501 | 0.503 · 0.596 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.591 [0.572, 0.611] | 0.635 [0.614, 0.662] | 0.630 [0.611, 0.649] | 0.525 · 0.705 | 0.611 · 0.641 | 0.662 · 0.798 | 0.528 · 0.553 | 0.624 · 0.597 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.577 [0.559, 0.593] | 0.630 [0.613, 0.649] | 0.625 [0.606, 0.643] | 0.601 · 0.749 | 0.602 · 0.629 | 0.561 · 0.718 | 0.488 · 0.516 | 0.660 · 0.659 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.588 [0.569, 0.607] | 0.612 [0.594, 0.634] | 0.618 [0.600, 0.638] | 0.560 · 0.665 | 0.588 · 0.654 | 0.583 · 0.771 | 0.550 · 0.567 | 0.652 · 0.617 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.531 [0.513, 0.550] | 0.591 [0.574, 0.612] | 0.569 [0.554, 0.584] | 0.578 · 0.764 | 0.543 · 0.611 | 0.509 · 0.708 | 0.524 · 0.460 | 0.599 · 0.623 |
| **six-head small ResNet, SGD, UPGrad** | 0.595 [0.575, 0.617] | 0.636 [0.616, 0.659] | 0.627 [0.608, 0.646] | 0.601 · 0.750 | 0.593 · 0.675 | 0.599 · 0.730 | 0.536 · 0.550 | 0.621 · 0.588 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.482 · 0.525 | 0.492 · 0.372 | 0.526 · 0.717 |
| **six-head small ResNet, SGD, MGDA** | 0.485 · 0.531 | 0.546 · 0.464 | 0.511 · 0.682 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.501 · 0.527 | 0.444 · 0.325 | 0.528 · 0.712 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.517 · 0.570 | 0.548 · 0.455 | 0.532 · 0.695 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.489 · 0.529 | 0.532 · 0.430 | 0.501 · 0.717 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.515 · 0.541 | 0.516 · 0.435 | 0.449 · 0.654 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.463 · 0.519 | 0.464 · 0.319 | 0.436 · 0.675 |
| **six-head small ResNet, SGD, UPGrad** | 0.525 · 0.594 | 0.524 · 0.396 | 0.527 · 0.706 |
