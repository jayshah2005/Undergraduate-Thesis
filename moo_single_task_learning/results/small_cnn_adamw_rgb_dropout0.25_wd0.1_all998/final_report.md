# Six-head CNN (MOO): CNN, AdamW, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998`.

**What finished.**

- six-head CNN, AdamW, LS: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-GN: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-LN: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-LGN: 5 seeds × 5 folds
- six-head CNN, AdamW, UPGrad: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.675 | 0.693 | 0.595 · 0.636 | 0.655 · 0.707 | 0.807 · 0.850 | 0.695 · 0.730 | 0.625 · 0.677 |
| **six-head CNN, AdamW, LS** | 0.872 ± 0.012 | 0.933 ± 0.006 | 0.779 · 0.817 | 0.879 · 0.963 | 0.959 · 0.993 | 0.855 · 0.947 | 0.889 · 0.977 |
| **six-head CNN, AdamW, MGDA** | 0.811 ± 0.020 | 0.892 ± 0.021 | 0.668 · 0.761 | 0.782 · 0.911 | 0.920 · 0.973 | 0.868 · 0.941 | 0.817 · 0.918 |
| **six-head CNN, AdamW, MGDA-GN** | 0.807 ± 0.027 | 0.882 ± 0.018 | 0.676 · 0.770 | 0.811 · 0.924 | 0.890 · 0.960 | 0.832 · 0.924 | 0.828 · 0.929 |
| **six-head CNN, AdamW, MGDA-LN** | 0.828 ± 0.015 | 0.906 ± 0.009 | 0.700 · 0.796 | 0.831 · 0.928 | 0.917 · 0.976 | 0.854 · 0.941 | 0.840 · 0.942 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.848 ± 0.012 | 0.926 ± 0.011 | 0.732 · 0.820 | 0.867 · 0.957 | 0.939 · 0.986 | 0.879 · 0.956 | 0.824 · 0.930 |
| **six-head CNN, AdamW, UPGrad** | 0.877 ± 0.015 | 0.940 ± 0.016 | 0.771 · 0.834 | 0.880 · 0.964 | 0.965 · 0.996 | 0.886 · 0.962 | 0.883 · 0.975 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **six-head CNN, AdamW, LS** | 0.729 ± 0.006 | 0.392 ± 0.007 | 0.743 · 0.504 | 0.732 · 0.554 | 0.779 · 0.528 | 0.621 · 0.243 | 0.763 · 0.425 |
| **six-head CNN, AdamW, MGDA** | 0.658 ± 0.025 | 0.393 ± 0.024 | 0.591 · 0.476 | 0.690 · 0.575 | 0.762 · 0.522 | 0.631 · 0.214 | 0.657 · 0.380 |
| **six-head CNN, AdamW, MGDA-GN** | 0.681 ± 0.014 | 0.395 ± 0.015 | 0.649 · 0.495 | 0.732 · 0.568 | 0.739 · 0.491 | 0.614 · 0.234 | 0.683 · 0.408 |
| **six-head CNN, AdamW, MGDA-LN** | 0.676 ± 0.007 | 0.391 ± 0.021 | 0.662 · 0.502 | 0.721 · 0.557 | 0.737 · 0.532 | 0.623 · 0.242 | 0.664 · 0.399 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.705 ± 0.010 | 0.394 ± 0.022 | 0.708 · 0.493 | 0.728 · 0.573 | 0.772 · 0.526 | 0.631 · 0.242 | 0.698 · 0.407 |
| **six-head CNN, AdamW, UPGrad** | 0.730 ± 0.016 | 0.403 ± 0.018 | 0.731 · 0.522 | 0.738 · 0.576 | 0.784 · 0.538 | 0.627 · 0.248 | 0.766 · 0.453 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **six-head CNN, AdamW, LS** | 0.507 · 0.405 | 0.484 · 0.005 | 0.482 · 0.412 | 0.514 · 0.109 |
| **six-head CNN, AdamW, MGDA** | 0.431 · 0.384 | 0.485 · 0.005 | 0.466 · 0.480 | 0.507 · 0.113 |
| **six-head CNN, AdamW, MGDA-GN** | 0.453 · 0.395 | 0.470 · 0.005 | 0.478 · 0.451 | 0.516 · 0.141 |
| **six-head CNN, AdamW, MGDA-LN** | 0.462 · 0.395 | 0.476 · 0.005 | 0.450 · 0.433 | 0.494 · 0.134 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.477 · 0.400 | 0.484 · 0.006 | 0.471 · 0.423 | 0.498 · 0.135 |
| **six-head CNN, AdamW, UPGrad** | 0.493 · 0.409 | 0.488 · 0.005 | 0.485 · 0.433 | 0.531 · 0.123 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **six-head CNN, AdamW, LS** | 0.691 ± 0.005 | 0.853 ± 0.002 | 0.656 · 0.841 | 0.682 · 0.863 | 0.724 · 0.901 | 0.662 · 0.783 | 0.721 · 0.872 |
| **six-head CNN, AdamW, MGDA** | 0.679 ± 0.017 | 0.832 ± 0.011 | 0.623 · 0.831 | 0.670 · 0.848 | 0.751 · 0.901 | 0.658 · 0.774 | 0.686 · 0.838 |
| **six-head CNN, AdamW, MGDA-GN** | 0.678 ± 0.012 | 0.841 ± 0.010 | 0.630 · 0.836 | 0.673 · 0.848 | 0.748 · 0.906 | 0.643 · 0.765 | 0.687 · 0.860 |
| **six-head CNN, AdamW, MGDA-LN** | 0.684 ± 0.012 | 0.841 ± 0.010 | 0.638 · 0.851 | 0.675 · 0.844 | 0.755 · 0.894 | 0.644 · 0.764 | 0.699 · 0.858 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.689 ± 0.005 | 0.846 ± 0.005 | 0.653 · 0.851 | 0.676 · 0.852 | 0.759 · 0.901 | 0.653 · 0.778 | 0.698 · 0.865 |
| **six-head CNN, AdamW, UPGrad** | 0.692 ± 0.004 | 0.852 ± 0.003 | 0.645 · 0.846 | 0.684 · 0.867 | 0.734 · 0.902 | 0.658 · 0.777 | 0.728 · 0.876 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **six-head CNN, AdamW, LS** | 0.494 · 0.547 | 0.503 · 0.964 | 0.518 · 0.486 | 0.521 · 0.712 |
| **six-head CNN, AdamW, MGDA** | 0.492 · 0.545 | 0.508 · 0.955 | 0.536 · 0.487 | 0.520 · 0.670 |
| **six-head CNN, AdamW, MGDA-GN** | 0.474 · 0.537 | 0.492 · 0.964 | 0.544 · 0.499 | 0.527 · 0.706 |
| **six-head CNN, AdamW, MGDA-LN** | 0.487 · 0.544 | 0.493 · 0.952 | 0.528 · 0.497 | 0.535 · 0.702 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.481 · 0.539 | 0.516 · 0.957 | 0.532 · 0.510 | 0.535 · 0.703 |
| **six-head CNN, AdamW, UPGrad** | 0.498 · 0.559 | 0.492 · 0.961 | 0.520 · 0.495 | 0.524 · 0.709 |
