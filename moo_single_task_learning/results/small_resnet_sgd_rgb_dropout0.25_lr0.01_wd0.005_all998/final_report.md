# Six-head CNN (MOO): small ResNet, SGD, RGB

**Training.** SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998`.

**What finished.**

- six-head small ResNet, SGD, LS: 5 seeds × 5 folds
- six-head small ResNet, SGD, MGDA: 5 seeds × 5 folds
- six-head small ResNet, SGD, MGDA-GN: 5 seeds × 5 folds
- six-head small ResNet, SGD, MGDA-LN: 5 seeds × 5 folds
- six-head small ResNet, SGD, MGDA-LGN: 5 seeds × 5 folds
- six-head small ResNet, SGD, UPGrad: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.675 | 0.693 | 0.595 · 0.636 | 0.655 · 0.707 | 0.807 · 0.850 | 0.695 · 0.730 | 0.625 · 0.677 |
| **six-head small ResNet, SGD, LS** | 0.830 ± 0.027 | 0.915 ± 0.014 | 0.710 · 0.813 | 0.837 · 0.952 | 0.962 · 0.989 | 0.825 · 0.923 | 0.818 · 0.975 |
| **six-head small ResNet, SGD, MGDA** | 0.812 ± 0.016 | 0.900 ± 0.010 | 0.688 · 0.776 | 0.816 · 0.941 | 0.923 · 0.979 | 0.863 · 0.948 | 0.771 · 0.900 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.834 ± 0.013 | 0.918 ± 0.010 | 0.672 · 0.796 | 0.834 · 0.939 | 0.929 · 0.983 | 0.875 · 0.949 | 0.858 · 0.953 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.832 ± 0.020 | 0.916 ± 0.010 | 0.730 · 0.801 | 0.802 · 0.948 | 0.936 · 0.985 | 0.860 · 0.951 | 0.831 · 0.949 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.837 ± 0.018 | 0.914 ± 0.015 | 0.760 · 0.817 | 0.817 · 0.954 | 0.931 · 0.982 | 0.840 · 0.929 | 0.839 · 0.946 |
| **six-head small ResNet, SGD, UPGrad** | 0.863 ± 0.021 | 0.931 ± 0.012 | 0.749 · 0.826 | 0.861 · 0.959 | 0.969 · 0.995 | 0.872 · 0.965 | 0.867 · 0.969 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **six-head small ResNet, SGD, LS** | 0.713 ± 0.008 | 0.410 ± 0.030 | 0.722 · 0.462 | 0.684 · 0.608 | 0.777 · 0.517 | 0.621 · 0.241 | 0.728 · 0.430 |
| **six-head small ResNet, SGD, MGDA** | 0.633 ± 0.043 | 0.383 ± 0.038 | 0.609 · 0.494 | 0.664 · 0.526 | 0.683 · 0.538 | 0.623 · 0.246 | 0.666 · 0.403 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.701 ± 0.018 | 0.387 ± 0.016 | 0.699 · 0.476 | 0.725 · 0.567 | 0.772 · 0.527 | 0.620 · 0.247 | 0.689 · 0.389 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.683 ± 0.022 | 0.381 ± 0.020 | 0.656 · 0.472 | 0.709 · 0.542 | 0.747 · 0.569 | 0.613 · 0.249 | 0.699 · 0.415 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.692 ± 0.026 | 0.409 ± 0.024 | 0.703 · 0.493 | 0.710 · 0.551 | 0.715 · 0.559 | 0.602 · 0.236 | 0.712 · 0.409 |
| **six-head small ResNet, SGD, UPGrad** | 0.713 ± 0.010 | 0.404 ± 0.014 | 0.719 · 0.505 | 0.719 · 0.604 | 0.776 · 0.527 | 0.622 · 0.236 | 0.713 · 0.416 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **six-head small ResNet, SGD, LS** | 0.495 · 0.422 | 0.461 · 0.005 | 0.484 · 0.459 | 0.515 · 0.131 |
| **six-head small ResNet, SGD, MGDA** | 0.443 · 0.405 | 0.482 · 0.006 | 0.429 · 0.432 | 0.507 · 0.117 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.467 · 0.391 | 0.482 · 0.006 | 0.456 · 0.426 | 0.498 · 0.121 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.472 · 0.409 | 0.473 · 0.005 | 0.459 · 0.424 | 0.504 · 0.117 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.501 · 0.420 | 0.473 · 0.005 | 0.466 · 0.448 | 0.503 · 0.113 |
| **six-head small ResNet, SGD, UPGrad** | 0.485 · 0.423 | 0.483 · 0.005 | 0.470 · 0.430 | 0.513 · 0.114 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **six-head small ResNet, SGD, LS** | 0.677 ± 0.014 | 0.845 ± 0.005 | 0.622 · 0.843 | 0.684 · 0.873 | 0.722 · 0.902 | 0.648 · 0.755 | 0.698 · 0.865 |
| **six-head small ResNet, SGD, MGDA** | 0.670 ± 0.020 | 0.841 ± 0.010 | 0.623 · 0.849 | 0.666 · 0.867 | 0.711 · 0.891 | 0.650 · 0.766 | 0.683 · 0.837 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.683 ± 0.008 | 0.844 ± 0.006 | 0.636 · 0.851 | 0.687 · 0.858 | 0.753 · 0.902 | 0.652 · 0.776 | 0.695 · 0.860 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.680 ± 0.011 | 0.836 ± 0.003 | 0.627 · 0.847 | 0.686 · 0.870 | 0.746 · 0.898 | 0.660 · 0.768 | 0.699 · 0.856 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.684 ± 0.008 | 0.839 ± 0.009 | 0.667 · 0.848 | 0.679 · 0.863 | 0.720 · 0.896 | 0.642 · 0.755 | 0.712 · 0.859 |
| **six-head small ResNet, SGD, UPGrad** | 0.688 ± 0.006 | 0.846 ± 0.007 | 0.626 · 0.842 | 0.696 · 0.872 | 0.734 · 0.900 | 0.655 · 0.776 | 0.715 · 0.871 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **six-head small ResNet, SGD, LS** | 0.484 · 0.536 | 0.528 · 0.960 | 0.525 · 0.529 | 0.520 · 0.720 |
| **six-head small ResNet, SGD, MGDA** | 0.486 · 0.536 | 0.519 · 0.962 | 0.535 · 0.500 | 0.502 · 0.704 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.470 · 0.520 | 0.465 · 0.962 | 0.520 · 0.483 | 0.534 · 0.701 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.487 · 0.522 | 0.482 · 0.951 | 0.516 · 0.452 | 0.546 · 0.711 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.491 · 0.530 | 0.471 · 0.957 | 0.525 · 0.486 | 0.539 · 0.719 |
| **six-head small ResNet, SGD, UPGrad** | 0.495 · 0.545 | 0.500 · 0.963 | 0.519 · 0.480 | 0.532 · 0.706 |
