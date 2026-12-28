# Six-head CNN (MOO): small ResNet, SGD, RGB

**Training.** SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998`.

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
| **six-head small ResNet, SGD, LS** | 0.860 ± 0.013 | 0.931 ± 0.017 | 0.730 · 0.791 | 0.885 · 0.973 | 0.960 · 0.993 | 0.866 · 0.963 | 0.858 · 0.970 |
| **six-head small ResNet, SGD, MGDA** | 0.839 ± 0.018 | 0.922 ± 0.020 | 0.661 · 0.768 | 0.845 · 0.952 | 0.923 · 0.978 | 0.900 · 0.965 | 0.868 · 0.952 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.852 ± 0.013 | 0.934 ± 0.006 | 0.688 · 0.784 | 0.851 · 0.963 | 0.937 · 0.984 | 0.882 · 0.964 | 0.902 · 0.970 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.822 ± 0.022 | 0.915 ± 0.014 | 0.666 · 0.816 | 0.795 · 0.943 | 0.948 · 0.990 | 0.867 · 0.942 | 0.832 · 0.933 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.859 ± 0.009 | 0.936 ± 0.007 | 0.737 · 0.835 | 0.827 · 0.955 | 0.950 · 0.989 | 0.889 · 0.957 | 0.893 · 0.969 |
| **six-head small ResNet, SGD, UPGrad** | 0.888 ± 0.024 | 0.954 ± 0.012 | 0.760 · 0.846 | 0.891 · 0.977 | 0.968 · 0.997 | 0.900 · 0.971 | 0.921 · 0.987 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **six-head small ResNet, SGD, LS** | 0.711 ± 0.005 | 0.410 ± 0.016 | 0.736 · 0.486 | 0.710 · 0.531 | 0.762 · 0.516 | 0.602 · 0.203 | 0.719 · 0.437 |
| **six-head small ResNet, SGD, MGDA** | 0.630 ± 0.025 | 0.386 ± 0.016 | 0.537 · 0.492 | 0.694 · 0.550 | 0.710 · 0.542 | 0.633 · 0.237 | 0.656 · 0.391 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.696 ± 0.022 | 0.383 ± 0.015 | 0.672 · 0.476 | 0.735 · 0.540 | 0.746 · 0.505 | 0.623 · 0.235 | 0.718 · 0.413 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.708 ± 0.019 | 0.412 ± 0.019 | 0.713 · 0.548 | 0.706 · 0.526 | 0.776 · 0.627 | 0.606 · 0.229 | 0.700 · 0.386 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.708 ± 0.016 | 0.386 ± 0.019 | 0.702 · 0.527 | 0.715 · 0.569 | 0.783 · 0.541 | 0.621 · 0.225 | 0.724 · 0.407 |
| **six-head small ResNet, SGD, UPGrad** | 0.709 ± 0.012 | 0.392 ± 0.017 | 0.715 · 0.496 | 0.706 · 0.533 | 0.765 · 0.581 | 0.613 · 0.217 | 0.731 · 0.435 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **six-head small ResNet, SGD, LS** | 0.494 · 0.451 | 0.475 · 0.005 | 0.478 · 0.439 | 0.488 · 0.104 |
| **six-head small ResNet, SGD, MGDA** | 0.431 · 0.391 | 0.494 · 0.005 | 0.432 · 0.432 | 0.493 · 0.113 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.464 · 0.383 | 0.490 · 0.005 | 0.457 · 0.415 | 0.496 · 0.114 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.486 · 0.407 | 0.477 · 0.005 | 0.503 · 0.495 | 0.524 · 0.139 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.481 · 0.370 | 0.486 · 0.005 | 0.464 · 0.436 | 0.498 · 0.112 |
| **six-head small ResNet, SGD, UPGrad** | 0.484 · 0.392 | 0.488 · 0.005 | 0.483 · 0.449 | 0.483 · 0.110 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **six-head small ResNet, SGD, LS** | 0.686 ± 0.009 | 0.849 ± 0.006 | 0.645 · 0.852 | 0.708 · 0.878 | 0.686 · 0.900 | 0.662 · 0.774 | 0.717 · 0.874 |
| **six-head small ResNet, SGD, MGDA** | 0.679 ± 0.010 | 0.842 ± 0.006 | 0.625 · 0.849 | 0.680 · 0.863 | 0.742 · 0.908 | 0.647 · 0.767 | 0.695 · 0.858 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.693 ± 0.007 | 0.852 ± 0.004 | 0.652 · 0.867 | 0.690 · 0.874 | 0.759 · 0.902 | 0.654 · 0.777 | 0.714 · 0.872 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.677 ± 0.017 | 0.844 ± 0.006 | 0.616 · 0.855 | 0.682 · 0.861 | 0.747 · 0.908 | 0.652 · 0.768 | 0.680 · 0.844 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.689 ± 0.011 | 0.851 ± 0.002 | 0.652 · 0.863 | 0.686 · 0.865 | 0.739 · 0.907 | 0.657 · 0.776 | 0.719 · 0.869 |
| **six-head small ResNet, SGD, UPGrad** | 0.688 ± 0.012 | 0.850 ± 0.006 | 0.646 · 0.861 | 0.692 · 0.863 | 0.714 · 0.898 | 0.659 · 0.774 | 0.717 · 0.867 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **six-head small ResNet, SGD, LS** | 0.501 · 0.556 | 0.511 · 0.955 | 0.522 · 0.539 | 0.517 · 0.736 |
| **six-head small ResNet, SGD, MGDA** | 0.494 · 0.534 | 0.474 · 0.966 | 0.533 · 0.487 | 0.517 · 0.705 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.488 · 0.528 | 0.492 · 0.962 | 0.530 · 0.508 | 0.526 · 0.739 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.475 · 0.528 | 0.465 · 0.967 | 0.517 · 0.478 | 0.552 · 0.709 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.492 · 0.534 | 0.473 · 0.964 | 0.513 · 0.516 | 0.534 · 0.721 |
| **six-head small ResNet, SGD, UPGrad** | 0.499 · 0.549 | 0.482 · 0.958 | 0.521 · 0.518 | 0.516 · 0.719 |
