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
- six-head CNN, AdamW, UPGrad: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.862 ± 0.025 | 0.937 ± 0.021 | 0.564 · 0.646 | 0.949 · 0.986 | 0.986 · 0.998 | 0.939 · 0.982 | 0.872 · 0.987 |
| **six-head CNN, AdamW, MGDA** | 0.850 ± 0.024 | 0.902 ± 0.037 | 0.644 · 0.669 | 0.901 · 0.953 | 0.966 · 0.985 | 0.839 · 0.943 | 0.902 · 0.980 |
| **six-head CNN, AdamW, MGDA-GN** | 0.772 ± 0.039 | 0.882 ± 0.016 | 0.461 · 0.582 | 0.964 · 0.992 | 0.921 · 0.968 | 0.891 · 0.957 | 0.625 · 0.797 |
| **six-head CNN, AdamW, MGDA-LN** | 0.827 ± 0.029 | 0.905 ± 0.039 | 0.523 · 0.604 | 0.898 · 0.964 | 0.951 · 0.992 | 0.898 · 0.960 | 0.863 · 0.961 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.840 ± 0.029 | 0.908 ± 0.018 | 0.592 · 0.693 | 0.920 · 0.982 | 0.954 · 0.984 | 0.854 · 0.928 | 0.883 · 0.953 |
| **six-head CNN, AdamW, SVD-PGA** | 0.714 ± 0.050 | 0.821 ± 0.032 | 0.494 · 0.562 | 0.855 · 0.926 | 0.751 · 0.912 | 0.836 · 0.906 | 0.632 · 0.833 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.775 ± 0.050 | 0.884 ± 0.043 | 0.508 · 0.595 | 0.902 · 0.950 | 0.965 · 0.987 | 0.890 · 0.951 | 0.610 · 0.808 |
| **six-head CNN, AdamW, UPGrad** | 0.860 ± 0.020 | 0.942 ± 0.022 | 0.539 · 0.643 | 0.950 · 0.995 | 0.976 · 0.995 | 0.946 · 0.980 | 0.892 · 0.985 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.735 ± 0.010 | 0.426 ± 0.027 | 0.690 · 0.532 | 0.795 · 0.584 | 0.799 · 0.551 | 0.627 · 0.223 | 0.767 · 0.426 |
| **six-head CNN, AdamW, MGDA** | 0.711 ± 0.028 | 0.426 ± 0.035 | 0.695 · 0.525 | 0.781 · 0.610 | 0.741 · 0.469 | 0.612 · 0.234 | 0.699 · 0.443 |
| **six-head CNN, AdamW, MGDA-GN** | 0.698 ± 0.016 | 0.425 ± 0.020 | 0.620 · 0.510 | 0.785 · 0.564 | 0.777 · 0.546 | 0.631 · 0.257 | 0.654 · 0.390 |
| **six-head CNN, AdamW, MGDA-LN** | 0.720 ± 0.022 | 0.411 ± 0.024 | 0.663 · 0.502 | 0.777 · 0.577 | 0.786 · 0.528 | 0.623 · 0.216 | 0.739 · 0.445 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.717 ± 0.033 | 0.413 ± 0.042 | 0.646 · 0.504 | 0.770 · 0.583 | 0.784 · 0.518 | 0.605 · 0.220 | 0.754 · 0.467 |
| **six-head CNN, AdamW, SVD-PGA** | 0.668 ± 0.032 | 0.385 ± 0.053 | 0.577 · 0.494 | 0.730 · 0.571 | 0.728 · 0.531 | 0.609 · 0.213 | 0.724 · 0.425 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.682 ± 0.038 | 0.391 ± 0.041 | 0.623 · 0.479 | 0.756 · 0.575 | 0.795 · 0.489 | 0.630 · 0.254 | 0.654 · 0.424 |
| **six-head CNN, AdamW, UPGrad** | 0.732 ± 0.018 | 0.431 ± 0.023 | 0.661 · 0.516 | 0.796 · 0.605 | 0.797 · 0.540 | 0.628 · 0.227 | 0.766 · 0.436 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.492 · 0.387 | 0.498 · 0.004 | 0.492 · 0.471 | 0.499 · 0.117 |
| **six-head CNN, AdamW, MGDA** | 0.508 · 0.415 | 0.491 · 0.004 | 0.479 · 0.480 | 0.496 · 0.139 |
| **six-head CNN, AdamW, MGDA-GN** | 0.482 · 0.382 | 0.470 · 0.004 | 0.501 · 0.510 | 0.504 · 0.116 |
| **six-head CNN, AdamW, MGDA-LN** | 0.478 · 0.373 | 0.480 · 0.004 | 0.493 · 0.481 | 0.515 · 0.150 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.497 · 0.447 | 0.455 · 0.004 | 0.487 · 0.440 | 0.523 · 0.139 |
| **six-head CNN, AdamW, SVD-PGA** | 0.462 · 0.368 | 0.463 · 0.010 | 0.508 · 0.479 | 0.505 · 0.138 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.472 · 0.382 | 0.458 · 0.005 | 0.489 · 0.457 | 0.487 · 0.122 |
| **six-head CNN, AdamW, UPGrad** | 0.487 · 0.405 | 0.487 · 0.004 | 0.491 · 0.475 | 0.515 · 0.153 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.695 ± 0.004 | 0.851 ± 0.004 | 0.638 · 0.813 | 0.673 · 0.859 | 0.761 · 0.911 | 0.660 · 0.794 | 0.724 · 0.874 |
| **six-head CNN, AdamW, MGDA** | 0.676 ± 0.022 | 0.832 ± 0.014 | 0.621 · 0.803 | 0.652 · 0.845 | 0.755 · 0.904 | 0.653 · 0.775 | 0.711 · 0.869 |
| **six-head CNN, AdamW, MGDA-GN** | 0.648 ± 0.019 | 0.822 ± 0.009 | 0.580 · 0.828 | 0.657 · 0.849 | 0.755 · 0.909 | 0.648 · 0.767 | 0.623 · 0.818 |
| **six-head CNN, AdamW, MGDA-LN** | 0.672 ± 0.018 | 0.836 ± 0.008 | 0.607 · 0.813 | 0.669 · 0.848 | 0.730 · 0.906 | 0.662 · 0.785 | 0.709 · 0.871 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.673 ± 0.023 | 0.832 ± 0.014 | 0.607 · 0.844 | 0.677 · 0.860 | 0.749 · 0.901 | 0.647 · 0.769 | 0.729 · 0.860 |
| **six-head CNN, AdamW, SVD-PGA** | 0.635 ± 0.033 | 0.815 ± 0.016 | 0.544 · 0.799 | 0.642 · 0.840 | 0.685 · 0.891 | 0.645 · 0.763 | 0.648 · 0.845 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.669 ± 0.028 | 0.836 ± 0.010 | 0.580 · 0.825 | 0.666 · 0.861 | 0.760 · 0.909 | 0.660 · 0.777 | 0.656 · 0.844 |
| **six-head CNN, AdamW, UPGrad** | 0.684 ± 0.020 | 0.845 ± 0.005 | 0.623 · 0.827 | 0.677 · 0.864 | 0.742 · 0.906 | 0.661 · 0.796 | 0.732 · 0.877 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.508 · 0.576 | 0.507 · 0.968 | 0.530 · 0.442 | 0.501 · 0.681 |
| **six-head CNN, AdamW, MGDA** | 0.497 · 0.539 | 0.543 · 0.958 | 0.519 · 0.409 | 0.490 · 0.679 |
| **six-head CNN, AdamW, MGDA-GN** | 0.479 · 0.534 | 0.522 · 0.963 | 0.514 · 0.419 | 0.494 · 0.690 |
| **six-head CNN, AdamW, MGDA-LN** | 0.491 · 0.538 | 0.540 · 0.969 | 0.511 · 0.420 | 0.475 · 0.662 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.489 · 0.531 | 0.524 · 0.964 | 0.509 · 0.406 | 0.492 · 0.675 |
| **six-head CNN, AdamW, SVD-PGA** | 0.487 · 0.565 | 0.530 · 0.960 | 0.531 · 0.459 | 0.466 · 0.680 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.507 · 0.572 | 0.547 · 0.962 | 0.522 · 0.435 | 0.521 · 0.721 |
| **six-head CNN, AdamW, UPGrad** | 0.504 · 0.563 | 0.525 · 0.967 | 0.512 · 0.413 | 0.486 · 0.671 |
