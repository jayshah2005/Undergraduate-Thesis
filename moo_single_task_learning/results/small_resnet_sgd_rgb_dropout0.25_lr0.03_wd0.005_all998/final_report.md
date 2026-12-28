# Six-head CNN (MOO): small ResNet, SGD, RGB

**Training.** SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998`.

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
| **six-head small ResNet, SGD, LS** | 0.797 ± 0.022 | 0.878 ± 0.025 | 0.694 · 0.799 | 0.728 · 0.877 | 0.897 · 0.965 | 0.855 · 0.943 | 0.813 · 0.927 |
| **six-head small ResNet, SGD, MGDA** | 0.768 ± 0.007 | 0.860 ± 0.010 | 0.671 · 0.773 | 0.714 · 0.875 | 0.897 · 0.956 | 0.802 · 0.932 | 0.758 · 0.890 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.791 ± 0.034 | 0.871 ± 0.030 | 0.642 · 0.759 | 0.788 · 0.897 | 0.902 · 0.973 | 0.832 · 0.929 | 0.791 · 0.939 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.806 ± 0.033 | 0.889 ± 0.017 | 0.703 · 0.812 | 0.774 · 0.901 | 0.893 · 0.963 | 0.880 · 0.946 | 0.779 · 0.912 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.794 ± 0.017 | 0.877 ± 0.016 | 0.738 · 0.817 | 0.752 · 0.906 | 0.902 · 0.963 | 0.831 · 0.939 | 0.747 · 0.854 |
| **six-head small ResNet, SGD, UPGrad** | 0.833 ± 0.020 | 0.906 ± 0.019 | 0.740 · 0.821 | 0.750 · 0.923 | 0.940 · 0.981 | 0.880 · 0.950 | 0.856 · 0.966 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **six-head small ResNet, SGD, LS** | 0.680 ± 0.023 | 0.408 ± 0.042 | 0.688 · 0.472 | 0.667 · 0.549 | 0.745 · 0.576 | 0.603 · 0.300 | 0.711 · 0.383 |
| **six-head small ResNet, SGD, MGDA** | 0.636 ± 0.036 | 0.424 ± 0.039 | 0.616 · 0.494 | 0.660 · 0.549 | 0.713 · 0.552 | 0.591 · 0.218 | 0.617 · 0.405 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.686 ± 0.033 | 0.434 ± 0.056 | 0.659 · 0.536 | 0.708 · 0.605 | 0.750 · 0.541 | 0.610 · 0.219 | 0.704 · 0.392 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.680 ± 0.014 | 0.398 ± 0.023 | 0.659 · 0.457 | 0.674 · 0.505 | 0.749 · 0.559 | 0.628 · 0.275 | 0.695 · 0.378 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.659 ± 0.019 | 0.408 ± 0.020 | 0.661 · 0.488 | 0.710 · 0.584 | 0.675 · 0.543 | 0.615 · 0.213 | 0.603 · 0.343 |
| **six-head small ResNet, SGD, UPGrad** | 0.698 ± 0.016 | 0.425 ± 0.020 | 0.713 · 0.509 | 0.686 · 0.556 | 0.742 · 0.569 | 0.629 · 0.233 | 0.708 · 0.424 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **six-head small ResNet, SGD, LS** | 0.465 · 0.402 | 0.446 · 0.005 | 0.486 · 0.483 | 0.500 · 0.131 |
| **six-head small ResNet, SGD, MGDA** | 0.442 · 0.434 | 0.480 · 0.005 | 0.470 · 0.492 | 0.489 · 0.113 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.481 · 0.443 | 0.471 · 0.006 | 0.485 · 0.508 | 0.502 · 0.114 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.450 · 0.442 | 0.450 · 0.006 | 0.474 · 0.435 | 0.515 · 0.117 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.462 · 0.424 | 0.471 · 0.005 | 0.480 · 0.482 | 0.537 · 0.123 |
| **six-head small ResNet, SGD, UPGrad** | 0.481 · 0.427 | 0.464 · 0.005 | 0.478 · 0.486 | 0.539 · 0.117 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **six-head small ResNet, SGD, LS** | 0.664 ± 0.012 | 0.834 ± 0.009 | 0.622 · 0.859 | 0.642 · 0.841 | 0.723 · 0.902 | 0.637 · 0.757 | 0.711 · 0.847 |
| **six-head small ResNet, SGD, MGDA** | 0.653 ± 0.004 | 0.833 ± 0.004 | 0.610 · 0.845 | 0.601 · 0.831 | 0.702 · 0.888 | 0.647 · 0.770 | 0.691 · 0.849 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.673 ± 0.020 | 0.839 ± 0.015 | 0.625 · 0.840 | 0.648 · 0.853 | 0.731 · 0.898 | 0.652 · 0.785 | 0.686 · 0.841 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.662 ± 0.016 | 0.836 ± 0.007 | 0.613 · 0.853 | 0.665 · 0.859 | 0.711 · 0.898 | 0.630 · 0.765 | 0.691 · 0.832 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.664 ± 0.015 | 0.835 ± 0.008 | 0.644 · 0.849 | 0.654 · 0.847 | 0.694 · 0.892 | 0.620 · 0.760 | 0.697 · 0.859 |
| **six-head small ResNet, SGD, UPGrad** | 0.679 ± 0.010 | 0.837 ± 0.006 | 0.626 · 0.862 | 0.671 · 0.870 | 0.734 · 0.904 | 0.649 · 0.757 | 0.719 · 0.859 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **six-head small ResNet, SGD, LS** | 0.480 · 0.535 | 0.490 · 0.963 | 0.521 · 0.496 | 0.514 · 0.690 |
| **six-head small ResNet, SGD, MGDA** | 0.484 · 0.533 | 0.496 · 0.965 | 0.547 · 0.501 | 0.470 · 0.694 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.479 · 0.538 | 0.502 · 0.969 | 0.536 · 0.502 | 0.542 · 0.721 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.490 · 0.526 | 0.522 · 0.967 | 0.532 · 0.490 | 0.508 · 0.719 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.492 · 0.538 | 0.514 · 0.967 | 0.530 · 0.495 | 0.483 · 0.677 |
| **six-head small ResNet, SGD, UPGrad** | 0.477 · 0.533 | 0.505 · 0.956 | 0.521 · 0.494 | 0.533 · 0.689 |
