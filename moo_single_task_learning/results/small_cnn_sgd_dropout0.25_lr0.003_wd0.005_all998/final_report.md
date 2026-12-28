# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998`.

**What finished.**

- six-head CNN, SGD, LS: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA-GN: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA-LN: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA-LGN: 5 seeds × 5 folds
- six-head CNN, SGD, UPGrad: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.889 ± 0.011 | 0.945 ± 0.011 | 0.602 · 0.685 | 0.960 · 0.993 | 0.992 · 0.999 | 0.945 · 0.970 | 0.947 · 0.992 |
| **six-head CNN, SGD, MGDA** | 0.872 ± 0.016 | 0.926 ± 0.010 | 0.613 · 0.678 | 0.907 · 0.979 | 0.990 · 0.998 | 0.918 · 0.956 | 0.931 · 0.986 |
| **six-head CNN, SGD, MGDA-GN** | 0.873 ± 0.017 | 0.917 ± 0.026 | 0.606 · 0.644 | 0.892 · 0.980 | 0.987 · 0.999 | 0.919 · 0.965 | 0.962 · 0.996 |
| **six-head CNN, SGD, MGDA-LN** | 0.874 ± 0.024 | 0.934 ± 0.012 | 0.633 · 0.676 | 0.901 · 0.971 | 0.983 · 0.998 | 0.946 · 0.972 | 0.907 · 0.981 |
| **six-head CNN, SGD, MGDA-LGN** | 0.871 ± 0.010 | 0.932 ± 0.025 | 0.605 · 0.660 | 0.925 · 0.980 | 0.990 · 0.999 | 0.931 · 0.967 | 0.906 · 0.990 |
| **six-head CNN, SGD, UPGrad** | 0.890 ± 0.013 | 0.956 ± 0.007 | 0.615 · 0.652 | 0.951 · 0.988 | 0.989 · 0.998 | 0.966 · 0.986 | 0.932 · 0.996 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.750 ± 0.009 | 0.475 ± 0.046 | 0.738 · 0.561 | 0.795 · 0.604 | 0.795 · 0.506 | 0.624 · 0.246 | 0.770 · 0.427 |
| **six-head CNN, SGD, MGDA** | 0.711 ± 0.024 | 0.430 ± 0.016 | 0.635 · 0.518 | 0.775 · 0.590 | 0.775 · 0.530 | 0.648 · 0.246 | 0.745 · 0.442 |
| **six-head CNN, SGD, MGDA-GN** | 0.748 ± 0.006 | 0.396 ± 0.024 | 0.735 · 0.507 | 0.768 · 0.541 | 0.793 · 0.529 | 0.639 · 0.232 | 0.797 · 0.429 |
| **six-head CNN, SGD, MGDA-LN** | 0.707 ± 0.036 | 0.419 ± 0.026 | 0.626 · 0.537 | 0.784 · 0.606 | 0.771 · 0.511 | 0.627 · 0.227 | 0.765 · 0.451 |
| **six-head CNN, SGD, MGDA-LGN** | 0.738 ± 0.012 | 0.406 ± 0.005 | 0.711 · 0.543 | 0.778 · 0.618 | 0.795 · 0.566 | 0.625 · 0.210 | 0.778 · 0.435 |
| **six-head CNN, SGD, UPGrad** | 0.738 ± 0.017 | 0.425 ± 0.028 | 0.695 · 0.507 | 0.787 · 0.618 | 0.800 · 0.496 | 0.627 · 0.237 | 0.779 · 0.436 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.501 · 0.429 | 0.491 · 0.005 | 0.493 · 0.534 | 0.509 · 0.134 |
| **six-head CNN, SGD, MGDA** | 0.488 · 0.426 | 0.498 · 0.004 | 0.491 · 0.467 | 0.507 · 0.144 |
| **six-head CNN, SGD, MGDA-GN** | 0.507 · 0.382 | 0.489 · 0.004 | 0.479 · 0.425 | 0.517 · 0.177 |
| **six-head CNN, SGD, MGDA-LN** | 0.490 · 0.383 | 0.497 · 0.004 | 0.465 · 0.480 | 0.499 · 0.151 |
| **six-head CNN, SGD, MGDA-LGN** | 0.513 · 0.358 | 0.496 · 0.004 | 0.485 · 0.450 | 0.514 · 0.179 |
| **six-head CNN, SGD, UPGrad** | 0.497 · 0.374 | 0.495 · 0.005 | 0.488 · 0.473 | 0.496 · 0.136 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.693 ± 0.007 | 0.848 ± 0.005 | 0.653 · 0.830 | 0.690 · 0.870 | 0.749 · 0.908 | 0.665 · 0.775 | 0.725 · 0.877 |
| **six-head CNN, SGD, MGDA** | 0.691 ± 0.009 | 0.843 ± 0.004 | 0.624 · 0.825 | 0.681 · 0.846 | 0.771 · 0.908 | 0.647 · 0.775 | 0.733 · 0.873 |
| **six-head CNN, SGD, MGDA-GN** | 0.698 ± 0.006 | 0.842 ± 0.009 | 0.663 · 0.816 | 0.664 · 0.839 | 0.768 · 0.905 | 0.658 · 0.783 | 0.743 · 0.875 |
| **six-head CNN, SGD, MGDA-LN** | 0.682 ± 0.015 | 0.841 ± 0.012 | 0.645 · 0.826 | 0.658 · 0.842 | 0.751 · 0.901 | 0.641 · 0.775 | 0.721 · 0.874 |
| **six-head CNN, SGD, MGDA-LGN** | 0.694 ± 0.008 | 0.842 ± 0.004 | 0.638 · 0.806 | 0.663 · 0.850 | 0.767 · 0.905 | 0.660 · 0.779 | 0.737 · 0.875 |
| **six-head CNN, SGD, UPGrad** | 0.687 ± 0.013 | 0.846 ± 0.003 | 0.650 · 0.825 | 0.662 · 0.856 | 0.726 · 0.906 | 0.665 · 0.786 | 0.736 · 0.875 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.486 · 0.535 | 0.508 · 0.958 | 0.513 · 0.405 | 0.500 · 0.669 |
| **six-head CNN, SGD, MGDA** | 0.492 · 0.551 | 0.524 · 0.973 | 0.532 · 0.464 | 0.495 · 0.662 |
| **six-head CNN, SGD, MGDA-GN** | 0.499 · 0.578 | 0.566 · 0.966 | 0.517 · 0.459 | 0.500 · 0.682 |
| **six-head CNN, SGD, MGDA-LN** | 0.487 · 0.539 | 0.523 · 0.961 | 0.534 · 0.449 | 0.489 · 0.681 |
| **six-head CNN, SGD, MGDA-LGN** | 0.490 · 0.539 | 0.531 · 0.964 | 0.535 · 0.447 | 0.500 · 0.665 |
| **six-head CNN, SGD, UPGrad** | 0.495 · 0.555 | 0.536 · 0.959 | 0.534 · 0.448 | 0.464 · 0.663 |
