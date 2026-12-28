# Six-head CNN (MOO): small ResNet, SGD, RGB

**Training.** SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998`.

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
| **six-head small ResNet, SGD, LS** | 0.372 ± 0.047 | 0.424 ± 0.061 | 0.328 · 0.417 | 0.367 · 0.453 | 0.416 · 0.466 | 0.319 · 0.363 | 0.434 · 0.516 |
| **six-head small ResNet, SGD, MGDA** | 0.726 ± 0.025 | 0.811 ± 0.022 | 0.623 · 0.755 | 0.688 · 0.839 | 0.866 · 0.946 | 0.745 · 0.898 | 0.708 · 0.882 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.729 ± 0.008 | 0.810 ± 0.018 | 0.658 · 0.740 | 0.688 · 0.841 | 0.866 · 0.939 | 0.722 · 0.891 | 0.714 · 0.875 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.739 ± 0.010 | 0.811 ± 0.024 | 0.618 · 0.725 | 0.719 · 0.837 | 0.815 · 0.888 | 0.818 · 0.899 | 0.726 · 0.851 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.753 ± 0.027 | 0.825 ± 0.028 | 0.682 · 0.787 | 0.694 · 0.860 | 0.833 · 0.923 | 0.796 · 0.903 | 0.757 · 0.867 |
| **six-head small ResNet, SGD, UPGrad** | 0.737 ± 0.029 | 0.796 ± 0.044 | 0.637 · 0.734 | 0.702 · 0.834 | 0.845 · 0.902 | 0.784 · 0.896 | 0.718 · 0.840 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **six-head small ResNet, SGD, LS** | 0.568 ± 0.011 | 0.327 ± 0.021 | 0.525 · 0.332 | 0.555 · 0.428 | 0.571 · 0.352 | 0.523 · 0.165 | 0.557 · 0.300 |
| **six-head small ResNet, SGD, MGDA** | 0.644 ± 0.025 | 0.398 ± 0.023 | 0.668 · 0.494 | 0.631 · 0.544 | 0.669 · 0.511 | 0.575 · 0.254 | 0.680 · 0.390 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.663 ± 0.022 | 0.415 ± 0.045 | 0.674 · 0.476 | 0.674 · 0.534 | 0.709 · 0.539 | 0.607 · 0.248 | 0.661 · 0.376 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.643 ± 0.033 | 0.420 ± 0.022 | 0.657 · 0.511 | 0.664 · 0.549 | 0.652 · 0.538 | 0.599 · 0.292 | 0.649 · 0.406 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.664 ± 0.026 | 0.389 ± 0.040 | 0.653 · 0.449 | 0.663 · 0.483 | 0.717 · 0.537 | 0.615 · 0.297 | 0.645 · 0.387 |
| **six-head small ResNet, SGD, UPGrad** | 0.643 ± 0.032 | 0.397 ± 0.041 | 0.635 · 0.471 | 0.615 · 0.493 | 0.726 · 0.525 | 0.619 · 0.292 | 0.651 · 0.389 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **six-head small ResNet, SGD, LS** | 0.549 · 0.501 | 0.447 · 0.008 | 0.532 · 0.514 | 0.474 · 0.112 |
| **six-head small ResNet, SGD, MGDA** | 0.475 · 0.436 | 0.443 · 0.005 | 0.464 · 0.475 | 0.509 · 0.118 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.461 · 0.437 | 0.449 · 0.006 | 0.472 · 0.482 | 0.492 · 0.113 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.458 · 0.450 | 0.450 · 0.005 | 0.488 · 0.502 | 0.513 · 0.146 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.479 · 0.416 | 0.444 · 0.005 | 0.480 · 0.462 | 0.526 · 0.125 |
| **six-head small ResNet, SGD, UPGrad** | 0.460 · 0.451 | 0.407 · 0.005 | 0.479 · 0.485 | 0.506 · 0.133 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **six-head small ResNet, SGD, LS** | 0.562 ± 0.035 | 0.719 ± 0.051 | 0.562 · 0.790 | 0.558 · 0.753 | 0.549 · 0.751 | 0.532 · 0.656 | 0.597 · 0.740 |
| **six-head small ResNet, SGD, MGDA** | 0.615 ± 0.017 | 0.803 ± 0.021 | 0.626 · 0.868 | 0.616 · 0.841 | 0.622 · 0.880 | 0.608 · 0.731 | 0.653 · 0.807 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.669 ± 0.013 | 0.834 ± 0.008 | 0.635 · 0.850 | 0.656 · 0.861 | 0.733 · 0.903 | 0.625 · 0.766 | 0.686 · 0.845 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.653 ± 0.018 | 0.824 ± 0.020 | 0.616 · 0.853 | 0.629 · 0.834 | 0.699 · 0.892 | 0.640 · 0.749 | 0.664 · 0.825 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.640 ± 0.015 | 0.816 ± 0.013 | 0.599 · 0.853 | 0.654 · 0.852 | 0.686 · 0.883 | 0.584 · 0.741 | 0.694 · 0.818 |
| **six-head small ResNet, SGD, UPGrad** | 0.659 ± 0.013 | 0.820 ± 0.014 | 0.615 · 0.839 | 0.648 · 0.846 | 0.685 · 0.867 | 0.637 · 0.745 | 0.682 · 0.826 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **six-head small ResNet, SGD, LS** | 0.502 · 0.534 | 0.508 · 0.961 | 0.536 · 0.390 | 0.505 · 0.703 |
| **six-head small ResNet, SGD, MGDA** | 0.481 · 0.529 | 0.527 · 0.967 | 0.495 · 0.378 | 0.487 · 0.715 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.483 · 0.521 | 0.517 · 0.962 | 0.528 · 0.475 | 0.528 · 0.732 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.488 · 0.536 | 0.530 · 0.962 | 0.545 · 0.479 | 0.512 · 0.749 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.476 · 0.524 | 0.507 · 0.962 | 0.546 · 0.467 | 0.497 · 0.714 |
| **six-head small ResNet, SGD, UPGrad** | 0.500 · 0.524 | 0.511 · 0.963 | 0.523 · 0.456 | 0.533 · 0.708 |
