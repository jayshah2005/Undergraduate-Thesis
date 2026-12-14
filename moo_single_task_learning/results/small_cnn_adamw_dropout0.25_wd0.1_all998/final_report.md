# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998`.

**What finished.**

- six-head CNN, AdamW, LS: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-GN: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-LN: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-LGN: 5 seeds × 5 folds
- six-head CNN, AdamW, SVD-PGA: 5 seeds × 5 folds
- six-head CNN, AdamW, OSNMF-PGA: 5 seeds × 5 folds
- six-head CNN, AdamW, UPGrad: in progress (9 of 25 fold files so far)

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.889 [0.875, 0.902] | 0.964 [0.957, 0.970] | 0.590 · 0.659 | 0.965 · 0.991 | 0.995 · 1.000 | 0.980 · 0.992 | 0.915 · 0.999 |
| **six-head CNN, AdamW, MGDA** | 0.885 [0.871, 0.899] | 0.948 [0.940, 0.956] | 0.665 · 0.688 | 0.930 · 0.988 | 0.980 · 0.999 | 0.920 · 0.972 | 0.930 · 0.995 |
| **six-head CNN, AdamW, MGDA-GN** | 0.885 [0.872, 0.899] | 0.953 [0.948, 0.959] | 0.635 · 0.612 | 0.990 · 0.999 | 0.975 · 0.999 | 0.965 · 0.994 | 0.860 · 0.996 |
| **six-head CNN, AdamW, MGDA-LN** | 0.881 [0.867, 0.894] | 0.951 [0.944, 0.957] | 0.590 · 0.645 | 0.945 · 0.993 | 0.980 · 0.999 | 0.955 · 0.996 | 0.935 · 0.999 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.892 [0.880, 0.904] | 0.963 [0.958, 0.968] | 0.630 · 0.744 | 0.980 · 0.995 | 0.985 · 1.000 | 0.960 · 0.984 | 0.905 · 0.998 |
| **six-head CNN, AdamW, SVD-PGA** | 0.852 [0.837, 0.866] | 0.943 [0.935, 0.950] | 0.565 · 0.717 | 0.970 · 0.996 | 0.950 · 0.993 | 0.945 · 0.995 | 0.830 · 0.992 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.856 [0.840, 0.871] | 0.944 [0.935, 0.952] | 0.635 · 0.722 | 0.995 · 1.000 | 0.980 · 0.997 | 0.985 · 0.996 | 0.685 · 0.932 |
| **six-head CNN, AdamW, UPGrad** | in progress (9 fold files, 2 of 5 folds) |  |  |  |  |  |  |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.736 [0.721, 0.751] | 0.424 [0.403, 0.453] | 0.706 · 0.531 | 0.802 · 0.579 | 0.791 · 0.553 | 0.625 · 0.229 | 0.751 · 0.430 |
| **six-head CNN, AdamW, MGDA** | 0.752 [0.739, 0.763] | 0.420 [0.403, 0.443] | 0.764 · 0.531 | 0.791 · 0.626 | 0.791 · 0.447 | 0.625 · 0.269 | 0.758 · 0.531 |
| **six-head CNN, AdamW, MGDA-GN** | 0.724 [0.709, 0.741] | 0.436 [0.416, 0.461] | 0.681 · 0.559 | 0.795 · 0.532 | 0.783 · 0.560 | 0.633 · 0.237 | 0.729 · 0.429 |
| **six-head CNN, AdamW, MGDA-LN** | 0.743 [0.729, 0.756] | 0.389 [0.376, 0.407] | 0.764 · 0.517 | 0.791 · 0.577 | 0.783 · 0.488 | 0.625 · 0.216 | 0.723 · 0.437 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.747 [0.733, 0.760] | 0.401 [0.388, 0.423] | 0.745 · 0.549 | 0.791 · 0.600 | 0.783 · 0.539 | 0.622 · 0.224 | 0.757 · 0.439 |
| **six-head CNN, AdamW, SVD-PGA** | 0.721 [0.708, 0.734] | 0.394 [0.385, 0.407] | 0.619 · 0.555 | 0.807 · 0.597 | 0.791 · 0.533 | 0.630 · 0.186 | 0.802 · 0.449 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.716 [0.702, 0.731] | 0.389 [0.375, 0.410] | 0.663 · 0.535 | 0.791 · 0.563 | 0.793 · 0.471 | 0.627 · 0.278 | 0.734 · 0.442 |
| **six-head CNN, AdamW, UPGrad** | in progress (9 fold files, 2 of 5 folds) |  |  |  |  |  |  |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.485 · 0.363 | 0.498 · 0.004 | 0.486 · 0.460 | 0.500 · 0.102 |
| **six-head CNN, AdamW, MGDA** | 0.511 · 0.406 | 0.498 · 0.004 | 0.483 · 0.435 | 0.500 · 0.157 |
| **six-head CNN, AdamW, MGDA-GN** | 0.490 · 0.355 | 0.498 · 0.004 | 0.480 · 0.508 | 0.500 · 0.099 |
| **six-head CNN, AdamW, MGDA-LN** | 0.481 · 0.354 | 0.496 · 0.004 | 0.491 · 0.456 | 0.500 · 0.173 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.497 · 0.473 | 0.494 · 0.004 | 0.488 · 0.402 | 0.529 · 0.143 |
| **six-head CNN, AdamW, SVD-PGA** | 0.511 · 0.346 | 0.500 · 0.006 | 0.483 · 0.497 | 0.519 · 0.209 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.459 · 0.346 | 0.498 · 0.004 | 0.495 · 0.444 | 0.475 · 0.103 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.700 [0.689, 0.711] | 0.859 [0.852, 0.865] | 0.664 · 0.811 | 0.672 · 0.865 | 0.780 · 0.912 | 0.667 · 0.794 | 0.719 · 0.882 |
| **six-head CNN, AdamW, MGDA** | 0.690 [0.681, 0.700] | 0.845 [0.838, 0.852] | 0.678 · 0.805 | 0.684 · 0.858 | 0.762 · 0.906 | 0.669 · 0.767 | 0.696 · 0.878 |
| **six-head CNN, AdamW, MGDA-GN** | 0.696 [0.685, 0.708] | 0.852 [0.846, 0.859] | 0.675 · 0.830 | 0.669 · 0.858 | 0.777 · 0.912 | 0.654 · 0.770 | 0.726 · 0.875 |
| **six-head CNN, AdamW, MGDA-LN** | 0.695 [0.683, 0.707] | 0.843 [0.836, 0.851] | 0.662 · 0.810 | 0.691 · 0.861 | 0.768 · 0.908 | 0.667 · 0.783 | 0.713 · 0.881 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.696 [0.684, 0.708] | 0.844 [0.838, 0.851] | 0.662 · 0.870 | 0.691 · 0.867 | 0.774 · 0.904 | 0.669 · 0.777 | 0.726 · 0.879 |
| **six-head CNN, AdamW, SVD-PGA** | 0.681 [0.669, 0.692] | 0.849 [0.842, 0.857] | 0.571 · 0.837 | 0.683 · 0.853 | 0.678 · 0.910 | 0.673 · 0.778 | 0.750 · 0.879 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.715 [0.703, 0.727] | 0.861 [0.854, 0.867] | 0.682 · 0.862 | 0.693 · 0.877 | 0.787 · 0.916 | 0.669 · 0.798 | 0.744 · 0.879 |
| **six-head CNN, AdamW, UPGrad** | in progress (9 fold files, 2 of 5 folds) |  |  |  |  |  |  |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.490 · 0.574 | 0.498 · 0.970 | 0.525 · 0.471 | 0.508 · 0.680 |
| **six-head CNN, AdamW, MGDA** | 0.471 · 0.528 | 0.549 · 0.960 | 0.508 · 0.405 | 0.504 · 0.661 |
| **six-head CNN, AdamW, MGDA-GN** | 0.484 · 0.519 | 0.496 · 0.959 | 0.536 · 0.474 | 0.499 · 0.681 |
| **six-head CNN, AdamW, MGDA-LN** | 0.471 · 0.536 | 0.545 · 0.966 | 0.508 · 0.417 | 0.517 · 0.639 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.487 · 0.509 | 0.592 · 0.964 | 0.520 · 0.414 | 0.509 · 0.654 |
| **six-head CNN, AdamW, SVD-PGA** | 0.500 · 0.606 | 0.496 · 0.961 | 0.575 · 0.490 | 0.468 · 0.683 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.504 · 0.629 | 0.599 · 0.967 | 0.506 · 0.478 | 0.564 · 0.724 |
