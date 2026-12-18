# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998`.

**What finished.**

- six-head CNN, AdamW, LS: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-GN: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-LN: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-LGN: 5 seeds × 5 folds
- six-head CNN, AdamW, SVD-PGA: 5 seeds × 5 folds
- six-head CNN, AdamW, OSNMF-PGA: 5 seeds × 5 folds
- six-head CNN, AdamW, UPGrad: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.852 ± 0.023 | 0.922 ± 0.016 | 0.602 · 0.663 | 0.907 · 0.961 | 0.982 · 0.999 | 0.888 · 0.963 | 0.884 · 0.976 |
| **six-head CNN, AdamW, MGDA** | 0.827 ± 0.013 | 0.869 ± 0.037 | 0.617 · 0.682 | 0.881 · 0.945 | 0.965 · 0.990 | 0.867 · 0.950 | 0.807 · 0.872 |
| **six-head CNN, AdamW, MGDA-GN** | 0.737 ± 0.076 | 0.848 ± 0.086 | 0.417 · 0.587 | 0.854 · 0.953 | 0.879 · 0.910 | 0.891 · 0.941 | 0.644 · 0.826 |
| **six-head CNN, AdamW, MGDA-LN** | 0.771 ± 0.045 | 0.883 ± 0.017 | 0.423 · 0.636 | 0.845 · 0.958 | 0.948 · 0.986 | 0.856 · 0.921 | 0.784 · 0.909 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.823 ± 0.025 | 0.856 ± 0.052 | 0.563 · 0.633 | 0.909 · 0.941 | 0.967 · 0.990 | 0.848 · 0.948 | 0.828 · 0.871 |
| **six-head CNN, AdamW, SVD-PGA** | 0.730 ± 0.041 | 0.819 ± 0.067 | 0.495 · 0.630 | 0.839 · 0.922 | 0.875 · 0.956 | 0.788 · 0.910 | 0.653 · 0.799 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.759 ± 0.066 | 0.845 ± 0.056 | 0.518 · 0.595 | 0.851 · 0.936 | 0.947 · 0.981 | 0.752 · 0.882 | 0.728 · 0.838 |
| **six-head CNN, AdamW, UPGrad** | 0.870 ± 0.012 | 0.907 ± 0.016 | 0.646 · 0.634 | 0.943 · 0.988 | 0.981 · 0.995 | 0.905 · 0.973 | 0.876 · 0.974 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.743 ± 0.015 | 0.449 ± 0.040 | 0.729 · 0.539 | 0.787 · 0.607 | 0.793 · 0.532 | 0.631 · 0.236 | 0.763 · 0.422 |
| **six-head CNN, AdamW, MGDA** | 0.675 ± 0.025 | 0.411 ± 0.022 | 0.676 · 0.572 | 0.785 · 0.617 | 0.636 · 0.522 | 0.618 · 0.246 | 0.660 · 0.414 |
| **six-head CNN, AdamW, MGDA-GN** | 0.667 ± 0.033 | 0.408 ± 0.041 | 0.573 · 0.445 | 0.710 · 0.572 | 0.748 · 0.516 | 0.614 · 0.238 | 0.653 · 0.407 |
| **six-head CNN, AdamW, MGDA-LN** | 0.708 ± 0.015 | 0.445 ± 0.028 | 0.595 · 0.500 | 0.746 · 0.568 | 0.799 · 0.565 | 0.618 · 0.233 | 0.741 · 0.435 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.708 ± 0.027 | 0.427 ± 0.050 | 0.631 · 0.497 | 0.769 · 0.567 | 0.790 · 0.530 | 0.622 · 0.235 | 0.672 · 0.418 |
| **six-head CNN, AdamW, SVD-PGA** | 0.658 ± 0.049 | 0.413 ± 0.031 | 0.612 · 0.461 | 0.718 · 0.555 | 0.736 · 0.556 | 0.611 · 0.218 | 0.617 · 0.382 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.678 ± 0.019 | 0.411 ± 0.042 | 0.598 · 0.491 | 0.736 · 0.559 | 0.773 · 0.554 | 0.623 · 0.244 | 0.667 · 0.460 |
| **six-head CNN, AdamW, UPGrad** | 0.746 ± 0.010 | 0.446 ± 0.036 | 0.742 · 0.591 | 0.786 · 0.606 | 0.798 · 0.533 | 0.625 · 0.221 | 0.755 · 0.439 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.493 · 0.393 | 0.489 · 0.004 | 0.499 · 0.516 | 0.510 · 0.134 |
| **six-head CNN, AdamW, MGDA** | 0.485 · 0.381 | 0.496 · 0.004 | 0.482 · 0.503 | 0.512 · 0.177 |
| **six-head CNN, AdamW, MGDA-GN** | 0.488 · 0.428 | 0.408 · 0.005 | 0.488 · 0.470 | 0.501 · 0.116 |
| **six-head CNN, AdamW, MGDA-LN** | 0.502 · 0.428 | 0.454 · 0.004 | 0.502 · 0.521 | 0.541 · 0.149 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.480 · 0.405 | 0.478 · 0.005 | 0.510 · 0.487 | 0.525 · 0.146 |
| **six-head CNN, AdamW, SVD-PGA** | 0.478 · 0.401 | 0.466 · 0.005 | 0.488 · 0.511 | 0.500 · 0.117 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.468 · 0.407 | 0.460 · 0.004 | 0.497 · 0.471 | 0.514 · 0.125 |
| **six-head CNN, AdamW, UPGrad** | 0.508 · 0.372 | 0.493 · 0.004 | 0.497 · 0.530 | 0.495 · 0.127 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.698 ± 0.015 | 0.847 ± 0.009 | 0.649 · 0.822 | 0.685 · 0.862 | 0.752 · 0.905 | 0.668 · 0.782 | 0.725 · 0.874 |
| **six-head CNN, AdamW, MGDA** | 0.667 ± 0.022 | 0.825 ± 0.015 | 0.655 · 0.828 | 0.684 · 0.853 | 0.721 · 0.902 | 0.633 · 0.760 | 0.694 · 0.838 |
| **six-head CNN, AdamW, MGDA-GN** | 0.632 ± 0.010 | 0.793 ± 0.009 | 0.558 · 0.797 | 0.634 · 0.833 | 0.729 · 0.885 | 0.649 · 0.780 | 0.653 · 0.811 |
| **six-head CNN, AdamW, MGDA-LN** | 0.646 ± 0.010 | 0.822 ± 0.014 | 0.543 · 0.822 | 0.656 · 0.851 | 0.722 · 0.906 | 0.640 · 0.760 | 0.718 · 0.872 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.661 ± 0.013 | 0.824 ± 0.014 | 0.595 · 0.813 | 0.669 · 0.853 | 0.741 · 0.912 | 0.628 · 0.761 | 0.710 · 0.864 |
| **six-head CNN, AdamW, SVD-PGA** | 0.646 ± 0.022 | 0.808 ± 0.029 | 0.619 · 0.830 | 0.656 · 0.840 | 0.733 · 0.889 | 0.637 · 0.764 | 0.628 · 0.817 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.648 ± 0.025 | 0.819 ± 0.017 | 0.566 · 0.804 | 0.660 · 0.854 | 0.706 · 0.905 | 0.642 · 0.787 | 0.689 · 0.849 |
| **six-head CNN, AdamW, UPGrad** | 0.690 ± 0.010 | 0.843 ± 0.007 | 0.654 · 0.800 | 0.675 · 0.860 | 0.761 · 0.909 | 0.663 · 0.780 | 0.711 · 0.875 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.511 · 0.581 | 0.547 · 0.964 | 0.511 · 0.394 | 0.525 · 0.693 |
| **six-head CNN, AdamW, MGDA** | 0.474 · 0.524 | 0.519 · 0.960 | 0.514 · 0.368 | 0.490 · 0.687 |
| **six-head CNN, AdamW, MGDA-GN** | 0.506 · 0.540 | 0.512 · 0.960 | 0.497 · 0.379 | 0.480 · 0.651 |
| **six-head CNN, AdamW, MGDA-LN** | 0.484 · 0.555 | 0.538 · 0.969 | 0.506 · 0.413 | 0.484 · 0.667 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.489 · 0.540 | 0.546 · 0.967 | 0.528 · 0.415 | 0.483 · 0.675 |
| **six-head CNN, AdamW, SVD-PGA** | 0.489 · 0.531 | 0.534 · 0.960 | 0.493 · 0.355 | 0.521 · 0.704 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.491 · 0.556 | 0.546 · 0.965 | 0.510 · 0.405 | 0.477 · 0.677 |
| **six-head CNN, AdamW, UPGrad** | 0.484 · 0.532 | 0.515 · 0.965 | 0.525 · 0.444 | 0.489 · 0.682 |
