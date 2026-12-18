# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998`.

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
| **six-head CNN, AdamW, LS** | 0.888 ± 0.014 | 0.958 ± 0.009 | 0.595 · 0.648 | 0.975 · 0.999 | 0.983 · 0.998 | 0.960 · 0.992 | 0.927 · 0.995 |
| **six-head CNN, AdamW, MGDA** | 0.869 ± 0.012 | 0.938 ± 0.018 | 0.588 · 0.658 | 0.950 · 0.989 | 0.973 · 0.994 | 0.940 · 0.974 | 0.896 · 0.980 |
| **six-head CNN, AdamW, MGDA-GN** | 0.861 ± 0.035 | 0.928 ± 0.026 | 0.599 · 0.627 | 0.918 · 0.980 | 0.929 · 0.984 | 0.955 · 0.984 | 0.904 · 0.962 |
| **six-head CNN, AdamW, MGDA-LN** | 0.832 ± 0.038 | 0.904 ± 0.033 | 0.591 · 0.625 | 0.910 · 0.977 | 0.961 · 0.980 | 0.888 · 0.963 | 0.810 · 0.923 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.871 ± 0.023 | 0.938 ± 0.007 | 0.632 · 0.701 | 0.938 · 0.990 | 0.956 · 0.981 | 0.926 · 0.983 | 0.904 · 0.976 |
| **six-head CNN, AdamW, SVD-PGA** | 0.838 ± 0.017 | 0.921 ± 0.019 | 0.552 · 0.643 | 0.931 · 0.983 | 0.941 · 0.982 | 0.948 · 0.987 | 0.820 · 0.935 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.871 ± 0.031 | 0.938 ± 0.026 | 0.603 · 0.666 | 0.972 · 0.996 | 0.974 · 0.990 | 0.938 · 0.972 | 0.867 · 0.973 |
| **six-head CNN, AdamW, UPGrad** | 0.895 ± 0.008 | 0.962 ± 0.010 | 0.617 · 0.667 | 0.974 · 0.998 | 0.984 · 0.995 | 0.963 · 0.995 | 0.935 · 0.995 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.756 ± 0.008 | 0.443 ± 0.031 | 0.752 · 0.563 | 0.798 · 0.574 | 0.798 · 0.559 | 0.625 · 0.205 | 0.780 · 0.435 |
| **six-head CNN, AdamW, MGDA** | 0.733 ± 0.017 | 0.441 ± 0.033 | 0.687 · 0.553 | 0.779 · 0.582 | 0.797 · 0.527 | 0.631 · 0.243 | 0.752 · 0.456 |
| **six-head CNN, AdamW, MGDA-GN** | 0.731 ± 0.010 | 0.400 ± 0.015 | 0.722 · 0.552 | 0.775 · 0.604 | 0.751 · 0.545 | 0.616 · 0.206 | 0.762 · 0.457 |
| **six-head CNN, AdamW, MGDA-LN** | 0.729 ± 0.010 | 0.418 ± 0.038 | 0.720 · 0.538 | 0.763 · 0.560 | 0.788 · 0.549 | 0.622 · 0.222 | 0.739 · 0.450 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.733 ± 0.011 | 0.420 ± 0.027 | 0.713 · 0.550 | 0.765 · 0.579 | 0.786 · 0.533 | 0.623 · 0.180 | 0.755 · 0.459 |
| **six-head CNN, AdamW, SVD-PGA** | 0.719 ± 0.024 | 0.428 ± 0.038 | 0.705 · 0.552 | 0.777 · 0.576 | 0.741 · 0.494 | 0.629 · 0.205 | 0.717 · 0.419 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.748 ± 0.009 | 0.445 ± 0.045 | 0.753 · 0.545 | 0.789 · 0.587 | 0.801 · 0.546 | 0.622 · 0.203 | 0.751 · 0.476 |
| **six-head CNN, AdamW, UPGrad** | 0.747 ± 0.017 | 0.436 ± 0.027 | 0.717 · 0.573 | 0.788 · 0.583 | 0.801 · 0.542 | 0.612 · 0.200 | 0.775 · 0.427 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.505 · 0.417 | 0.491 · 0.004 | 0.501 · 0.467 | 0.502 · 0.118 |
| **six-head CNN, AdamW, MGDA** | 0.497 · 0.428 | 0.480 · 0.004 | 0.493 · 0.470 | 0.522 · 0.144 |
| **six-head CNN, AdamW, MGDA-GN** | 0.490 · 0.373 | 0.471 · 0.004 | 0.489 · 0.448 | 0.502 · 0.122 |
| **six-head CNN, AdamW, MGDA-LN** | 0.481 · 0.388 | 0.480 · 0.004 | 0.499 · 0.479 | 0.502 · 0.130 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.500 · 0.411 | 0.480 · 0.004 | 0.491 · 0.447 | 0.523 · 0.143 |
| **six-head CNN, AdamW, SVD-PGA** | 0.512 · 0.415 | 0.472 · 0.004 | 0.491 · 0.483 | 0.529 · 0.143 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.510 · 0.427 | 0.491 · 0.004 | 0.501 · 0.492 | 0.506 · 0.159 |
| **six-head CNN, AdamW, UPGrad** | 0.495 · 0.423 | 0.476 · 0.004 | 0.501 · 0.474 | 0.518 · 0.154 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.687 ± 0.017 | 0.850 ± 0.004 | 0.632 · 0.802 | 0.688 · 0.867 | 0.741 · 0.900 | 0.667 · 0.804 | 0.728 · 0.876 |
| **six-head CNN, AdamW, MGDA** | 0.675 ± 0.015 | 0.830 ± 0.011 | 0.608 · 0.820 | 0.681 · 0.854 | 0.729 · 0.896 | 0.656 · 0.772 | 0.722 · 0.865 |
| **six-head CNN, AdamW, MGDA-GN** | 0.677 ± 0.012 | 0.837 ± 0.009 | 0.624 · 0.799 | 0.674 · 0.854 | 0.722 · 0.893 | 0.665 · 0.788 | 0.711 · 0.861 |
| **six-head CNN, AdamW, MGDA-LN** | 0.680 ± 0.010 | 0.834 ± 0.005 | 0.644 · 0.810 | 0.663 · 0.841 | 0.735 · 0.899 | 0.653 · 0.785 | 0.714 · 0.858 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.681 ± 0.013 | 0.839 ± 0.011 | 0.627 · 0.815 | 0.685 · 0.856 | 0.740 · 0.897 | 0.662 · 0.777 | 0.714 · 0.868 |
| **six-head CNN, AdamW, SVD-PGA** | 0.672 ± 0.013 | 0.834 ± 0.007 | 0.611 · 0.809 | 0.682 · 0.848 | 0.725 · 0.899 | 0.651 · 0.787 | 0.708 · 0.848 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.671 ± 0.023 | 0.836 ± 0.007 | 0.614 · 0.802 | 0.660 · 0.850 | 0.757 · 0.907 | 0.661 · 0.781 | 0.701 · 0.860 |
| **six-head CNN, AdamW, UPGrad** | 0.688 ± 0.007 | 0.844 ± 0.004 | 0.646 · 0.821 | 0.687 · 0.854 | 0.734 · 0.903 | 0.666 · 0.795 | 0.729 · 0.877 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.486 · 0.529 | 0.545 · 0.967 | 0.503 · 0.412 | 0.513 · 0.697 |
| **six-head CNN, AdamW, MGDA** | 0.499 · 0.543 | 0.524 · 0.963 | 0.509 · 0.406 | 0.477 · 0.665 |
| **six-head CNN, AdamW, MGDA-GN** | 0.500 · 0.558 | 0.500 · 0.962 | 0.504 · 0.419 | 0.502 · 0.705 |
| **six-head CNN, AdamW, MGDA-LN** | 0.500 · 0.551 | 0.528 · 0.962 | 0.503 · 0.428 | 0.511 · 0.700 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.486 · 0.545 | 0.523 · 0.963 | 0.512 · 0.415 | 0.504 · 0.699 |
| **six-head CNN, AdamW, SVD-PGA** | 0.494 · 0.539 | 0.491 · 0.961 | 0.507 · 0.393 | 0.504 · 0.687 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.470 · 0.527 | 0.516 · 0.957 | 0.510 · 0.416 | 0.512 · 0.713 |
| **six-head CNN, AdamW, UPGrad** | 0.506 · 0.563 | 0.535 · 0.957 | 0.501 · 0.387 | 0.502 · 0.682 |
