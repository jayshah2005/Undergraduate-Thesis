# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998`.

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
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.523 ± 0.054 | 0.601 ± 0.072 | 0.575 · 0.705 | 0.457 · 0.498 | 0.571 · 0.642 | 0.566 · 0.591 | 0.448 · 0.605 |
| **six-head small ResNet, SGD, MGDA** | 0.795 ± 0.047 | 0.845 ± 0.030 | 0.566 · 0.662 | 0.781 · 0.872 | 0.926 · 0.982 | 0.852 · 0.950 | 0.848 · 0.938 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.793 ± 0.037 | 0.837 ± 0.040 | 0.578 · 0.642 | 0.835 · 0.926 | 0.930 · 0.979 | 0.776 · 0.921 | 0.847 · 0.931 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.812 ± 0.041 | 0.872 ± 0.032 | 0.660 · 0.685 | 0.857 · 0.959 | 0.925 · 0.988 | 0.882 · 0.929 | 0.737 · 0.881 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.803 ± 0.039 | 0.842 ± 0.037 | 0.574 · 0.675 | 0.841 · 0.930 | 0.954 · 0.988 | 0.843 · 0.932 | 0.803 · 0.927 |
| **six-head small ResNet, SGD, UPGrad** | 0.824 ± 0.027 | 0.884 ± 0.017 | 0.650 · 0.738 | 0.875 · 0.964 | 0.925 · 0.985 | 0.870 · 0.908 | 0.802 · 0.945 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.580 ± 0.036 | 0.318 ± 0.026 | 0.602 · 0.415 | 0.566 · 0.384 | 0.586 · 0.394 | 0.562 · 0.208 | 0.584 · 0.352 |
| **six-head small ResNet, SGD, MGDA** | 0.637 ± 0.062 | 0.409 ± 0.044 | 0.612 · 0.494 | 0.673 · 0.614 | 0.638 · 0.480 | 0.612 · 0.246 | 0.697 · 0.384 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.687 ± 0.028 | 0.461 ± 0.034 | 0.684 · 0.519 | 0.738 · 0.607 | 0.711 · 0.504 | 0.607 · 0.272 | 0.668 · 0.409 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.656 ± 0.040 | 0.422 ± 0.041 | 0.616 · 0.495 | 0.680 · 0.565 | 0.737 · 0.499 | 0.621 · 0.246 | 0.646 · 0.363 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.675 ± 0.024 | 0.424 ± 0.039 | 0.676 · 0.482 | 0.728 · 0.560 | 0.657 · 0.455 | 0.611 · 0.245 | 0.705 · 0.412 |
| **six-head small ResNet, SGD, UPGrad** | 0.706 ± 0.032 | 0.467 ± 0.024 | 0.677 · 0.545 | 0.733 · 0.597 | 0.726 · 0.471 | 0.606 · 0.291 | 0.716 · 0.422 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.482 · 0.419 | 0.491 · 0.012 | 0.491 · 0.466 | 0.495 · 0.108 |
| **six-head small ResNet, SGD, MGDA** | 0.455 · 0.416 | 0.483 · 0.005 | 0.486 · 0.485 | 0.505 · 0.137 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.465 · 0.439 | 0.496 · 0.005 | 0.532 · 0.523 | 0.500 · 0.144 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.459 · 0.413 | 0.459 · 0.005 | 0.511 · 0.509 | 0.482 · 0.110 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.486 · 0.414 | 0.482 · 0.006 | 0.482 · 0.503 | 0.523 · 0.118 |
| **six-head small ResNet, SGD, UPGrad** | 0.494 · 0.443 | 0.464 · 0.005 | 0.544 · 0.540 | 0.517 · 0.131 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.570 ± 0.028 | 0.734 ± 0.030 | 0.563 · 0.826 | 0.538 · 0.744 | 0.600 · 0.749 | 0.541 · 0.681 | 0.612 · 0.750 |
| **six-head small ResNet, SGD, MGDA** | 0.619 ± 0.022 | 0.798 ± 0.021 | 0.625 · 0.818 | 0.585 · 0.836 | 0.716 · 0.906 | 0.545 · 0.701 | 0.628 · 0.833 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.665 ± 0.014 | 0.824 ± 0.010 | 0.624 · 0.808 | 0.647 · 0.848 | 0.727 · 0.900 | 0.604 · 0.752 | 0.686 · 0.831 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.656 ± 0.032 | 0.820 ± 0.018 | 0.591 · 0.800 | 0.650 · 0.841 | 0.693 · 0.888 | 0.657 · 0.773 | 0.680 · 0.844 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.654 ± 0.036 | 0.822 ± 0.009 | 0.602 · 0.829 | 0.622 · 0.832 | 0.748 · 0.899 | 0.623 · 0.758 | 0.666 · 0.848 |
| **six-head small ResNet, SGD, UPGrad** | 0.674 ± 0.023 | 0.831 ± 0.009 | 0.625 · 0.852 | 0.675 · 0.849 | 0.771 · 0.913 | 0.632 · 0.756 | 0.648 · 0.834 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.494 · 0.542 | 0.577 · 0.970 | 0.533 · 0.387 | 0.479 · 0.659 |
| **six-head small ResNet, SGD, MGDA** | 0.489 · 0.537 | 0.532 · 0.964 | 0.528 · 0.423 | 0.504 · 0.679 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.516 · 0.567 | 0.488 · 0.969 | 0.528 · 0.419 | 0.526 · 0.696 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.508 · 0.558 | 0.528 · 0.967 | 0.540 · 0.433 | 0.499 · 0.686 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.510 · 0.543 | 0.507 · 0.966 | 0.534 · 0.438 | 0.560 · 0.711 |
| **six-head small ResNet, SGD, UPGrad** | 0.499 · 0.554 | 0.562 · 0.952 | 0.514 · 0.438 | 0.533 · 0.716 |
