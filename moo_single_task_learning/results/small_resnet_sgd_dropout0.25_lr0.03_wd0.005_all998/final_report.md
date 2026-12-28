# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005_all998`.

**What finished.**

- six-head small ResNet, SGD, MGDA-LN: in progress (2 of 25 fold files so far)
- six-head small ResNet, SGD, MGDA-LGN: 5 seeds × 5 folds
- six-head small ResNet, SGD, UPGrad: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, MGDA-LN** | in progress (2 fold files, 1 of 5 folds) |  |  |  |  |  |  |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.847 ± 0.026 | 0.897 ± 0.029 | 0.615 · 0.677 | 0.928 · 0.978 | 0.976 · 0.996 | 0.909 · 0.948 | 0.810 · 0.927 |
| **six-head small ResNet, SGD, UPGrad** | 0.882 ± 0.016 | 0.924 ± 0.017 | 0.662 · 0.726 | 0.935 · 0.982 | 0.984 · 0.998 | 0.929 · 0.935 | 0.901 · 0.987 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, MGDA-LN** | in progress (2 fold files, 1 of 5 folds) |  |  |  |  |  |  |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.690 ± 0.043 | 0.423 ± 0.028 | 0.640 · 0.486 | 0.776 · 0.607 | 0.683 · 0.504 | 0.606 · 0.194 | 0.714 · 0.412 |
| **six-head small ResNet, SGD, UPGrad** | 0.692 ± 0.025 | 0.453 ± 0.042 | 0.635 · 0.541 | 0.760 · 0.606 | 0.731 · 0.507 | 0.622 · 0.261 | 0.768 · 0.435 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.487 · 0.376 | 0.477 · 0.005 | 0.500 · 0.502 | 0.504 · 0.115 |
| **six-head small ResNet, SGD, UPGrad** | 0.477 · 0.427 | 0.496 · 0.004 | 0.471 · 0.515 | 0.499 · 0.138 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, MGDA-LN** | in progress (2 fold files, 1 of 5 folds) |  |  |  |  |  |  |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.655 ± 0.027 | 0.827 ± 0.013 | 0.624 · 0.835 | 0.656 · 0.849 | 0.697 · 0.885 | 0.631 · 0.791 | 0.691 · 0.843 |
| **six-head small ResNet, SGD, UPGrad** | 0.687 ± 0.007 | 0.846 ± 0.006 | 0.646 · 0.831 | 0.675 · 0.868 | 0.750 · 0.912 | 0.649 · 0.781 | 0.720 · 0.869 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.489 · 0.529 | 0.551 · 0.967 | 0.511 · 0.395 | 0.498 · 0.688 |
| **six-head small ResNet, SGD, UPGrad** | 0.497 · 0.540 | 0.525 · 0.966 | 0.521 · 0.448 | 0.507 · 0.694 |
