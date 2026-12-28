# Six-head CNN (MOO): small ResNet, SGD, RGB

**Training.** SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998`.

**What finished.**

- six-head small ResNet, SGD, MGDA-GN: in progress (6 of 25 fold files so far)
- six-head small ResNet, SGD, MGDA-LN: 5 seeds × 5 folds
- six-head small ResNet, SGD, MGDA-LGN: 5 seeds × 5 folds
- six-head small ResNet, SGD, UPGrad: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.675 | 0.693 | 0.595 · 0.636 | 0.655 · 0.707 | 0.807 · 0.850 | 0.695 · 0.730 | 0.625 · 0.677 |
| **six-head small ResNet, SGD, MGDA-GN** | in progress (6 fold files, 3 of 5 folds) |  |  |  |  |  |  |
| **six-head small ResNet, SGD, MGDA-LN** | 0.827 ± 0.020 | 0.918 ± 0.015 | 0.684 · 0.803 | 0.819 · 0.951 | 0.941 · 0.987 | 0.846 · 0.955 | 0.845 · 0.937 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.854 ± 0.005 | 0.932 ± 0.005 | 0.749 · 0.828 | 0.810 · 0.950 | 0.938 · 0.982 | 0.876 · 0.961 | 0.895 · 0.964 |
| **six-head small ResNet, SGD, UPGrad** | 0.878 ± 0.024 | 0.947 ± 0.006 | 0.752 · 0.832 | 0.883 · 0.973 | 0.962 · 0.995 | 0.869 · 0.961 | 0.925 · 0.987 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **six-head small ResNet, SGD, MGDA-GN** | in progress (6 fold files, 3 of 5 folds) |  |  |  |  |  |  |
| **six-head small ResNet, SGD, MGDA-LN** | 0.691 ± 0.020 | 0.410 ± 0.047 | 0.694 · 0.504 | 0.704 · 0.512 | 0.773 · 0.551 | 0.627 · 0.210 | 0.653 · 0.413 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.688 ± 0.018 | 0.369 ± 0.014 | 0.659 · 0.480 | 0.725 · 0.510 | 0.767 · 0.527 | 0.611 · 0.223 | 0.694 · 0.419 |
| **six-head small ResNet, SGD, UPGrad** | 0.714 ± 0.012 | 0.382 ± 0.020 | 0.707 · 0.488 | 0.710 · 0.499 | 0.765 · 0.553 | 0.610 · 0.219 | 0.769 · 0.429 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.463 · 0.405 | 0.486 · 0.005 | 0.457 · 0.459 | 0.524 · 0.133 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.451 · 0.352 | 0.487 · 0.005 | 0.458 · 0.421 | 0.501 · 0.109 |
| **six-head small ResNet, SGD, UPGrad** | 0.497 · 0.380 | 0.484 · 0.005 | 0.479 · 0.441 | 0.484 · 0.101 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **six-head small ResNet, SGD, MGDA-GN** | in progress (6 fold files, 3 of 5 folds) |  |  |  |  |  |  |
| **six-head small ResNet, SGD, MGDA-LN** | 0.681 ± 0.008 | 0.844 ± 0.005 | 0.644 · 0.864 | 0.687 · 0.860 | 0.741 · 0.903 | 0.649 · 0.768 | 0.687 · 0.854 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.685 ± 0.009 | 0.850 ± 0.002 | 0.640 · 0.862 | 0.685 · 0.872 | 0.739 · 0.902 | 0.641 · 0.764 | 0.713 · 0.874 |
| **six-head small ResNet, SGD, UPGrad** | 0.697 ± 0.008 | 0.856 ± 0.004 | 0.638 · 0.857 | 0.707 · 0.875 | 0.723 · 0.901 | 0.659 · 0.777 | 0.735 · 0.873 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.477 · 0.520 | 0.471 · 0.962 | 0.535 · 0.500 | 0.527 · 0.724 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.494 · 0.543 | 0.472 · 0.964 | 0.515 · 0.483 | 0.525 · 0.732 |
| **six-head small ResNet, SGD, UPGrad** | 0.512 · 0.579 | 0.483 · 0.960 | 0.520 · 0.518 | 0.539 · 0.729 |
