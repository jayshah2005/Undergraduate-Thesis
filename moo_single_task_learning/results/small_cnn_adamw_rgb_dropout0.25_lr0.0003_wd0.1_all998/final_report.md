# Six-head CNN (MOO): CNN, AdamW, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998`.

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
| **six-head CNN, AdamW, LS** | 0.880 ± 0.011 | 0.939 ± 0.007 | 0.747 · 0.814 | 0.867 · 0.959 | 0.961 · 0.994 | 0.907 · 0.950 | 0.921 · 0.985 |
| **six-head CNN, AdamW, MGDA** | 0.832 ± 0.011 | 0.912 ± 0.010 | 0.653 · 0.761 | 0.845 · 0.938 | 0.928 · 0.978 | 0.863 · 0.937 | 0.872 · 0.945 |
| **six-head CNN, AdamW, MGDA-GN** | 0.831 ± 0.007 | 0.911 ± 0.009 | 0.689 · 0.771 | 0.832 · 0.936 | 0.917 · 0.975 | 0.853 · 0.936 | 0.863 · 0.954 |
| **six-head CNN, AdamW, MGDA-LN** | 0.840 ± 0.009 | 0.919 ± 0.004 | 0.679 · 0.779 | 0.854 · 0.946 | 0.927 · 0.978 | 0.869 · 0.950 | 0.874 · 0.952 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.851 ± 0.009 | 0.920 ± 0.007 | 0.723 · 0.797 | 0.842 · 0.934 | 0.926 · 0.975 | 0.883 · 0.953 | 0.883 · 0.963 |
| **six-head CNN, AdamW, UPGrad** | 0.867 ± 0.020 | 0.929 ± 0.013 | 0.740 · 0.794 | 0.873 · 0.956 | 0.952 · 0.990 | 0.882 · 0.950 | 0.890 · 0.972 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **six-head CNN, AdamW, LS** | 0.727 ± 0.008 | 0.379 ± 0.013 | 0.739 · 0.516 | 0.734 · 0.544 | 0.775 · 0.528 | 0.621 · 0.210 | 0.765 · 0.421 |
| **six-head CNN, AdamW, MGDA** | 0.669 ± 0.011 | 0.389 ± 0.017 | 0.626 · 0.517 | 0.706 · 0.544 | 0.735 · 0.512 | 0.632 · 0.229 | 0.696 · 0.403 |
| **six-head CNN, AdamW, MGDA-GN** | 0.705 ± 0.016 | 0.383 ± 0.010 | 0.694 · 0.504 | 0.736 · 0.567 | 0.771 · 0.527 | 0.627 · 0.223 | 0.705 · 0.405 |
| **six-head CNN, AdamW, MGDA-LN** | 0.701 ± 0.013 | 0.379 ± 0.005 | 0.689 · 0.511 | 0.740 · 0.554 | 0.768 · 0.517 | 0.634 · 0.205 | 0.681 · 0.413 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.708 ± 0.008 | 0.386 ± 0.012 | 0.715 · 0.507 | 0.723 · 0.557 | 0.772 · 0.532 | 0.626 · 0.226 | 0.718 · 0.422 |
| **six-head CNN, AdamW, UPGrad** | 0.722 ± 0.012 | 0.400 ± 0.020 | 0.721 · 0.488 | 0.735 · 0.558 | 0.765 · 0.544 | 0.627 · 0.220 | 0.759 · 0.435 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **six-head CNN, AdamW, LS** | 0.496 · 0.373 | 0.486 · 0.005 | 0.487 · 0.414 | 0.494 · 0.131 |
| **six-head CNN, AdamW, MGDA** | 0.451 · 0.394 | 0.486 · 0.004 | 0.444 · 0.429 | 0.513 · 0.138 |
| **six-head CNN, AdamW, MGDA-GN** | 0.468 · 0.379 | 0.482 · 0.005 | 0.474 · 0.420 | 0.510 · 0.132 |
| **six-head CNN, AdamW, MGDA-LN** | 0.464 · 0.370 | 0.485 · 0.005 | 0.468 · 0.416 | 0.517 · 0.144 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.493 · 0.395 | 0.487 · 0.005 | 0.456 · 0.411 | 0.500 · 0.132 |
| **six-head CNN, AdamW, UPGrad** | 0.494 · 0.398 | 0.484 · 0.005 | 0.483 · 0.444 | 0.501 · 0.126 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **six-head CNN, AdamW, LS** | 0.692 ± 0.012 | 0.853 ± 0.004 | 0.657 · 0.841 | 0.691 · 0.855 | 0.712 · 0.900 | 0.660 · 0.783 | 0.721 · 0.878 |
| **six-head CNN, AdamW, MGDA** | 0.683 ± 0.012 | 0.842 ± 0.006 | 0.635 · 0.846 | 0.670 · 0.833 | 0.752 · 0.899 | 0.653 · 0.774 | 0.699 · 0.866 |
| **six-head CNN, AdamW, MGDA-GN** | 0.695 ± 0.007 | 0.846 ± 0.004 | 0.645 · 0.857 | 0.693 · 0.847 | 0.768 · 0.903 | 0.658 · 0.776 | 0.696 · 0.859 |
| **six-head CNN, AdamW, MGDA-LN** | 0.688 ± 0.006 | 0.842 ± 0.003 | 0.632 · 0.854 | 0.682 · 0.836 | 0.751 · 0.900 | 0.660 · 0.765 | 0.708 · 0.860 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.697 ± 0.013 | 0.848 ± 0.005 | 0.679 · 0.850 | 0.678 · 0.835 | 0.742 · 0.897 | 0.665 · 0.780 | 0.720 · 0.869 |
| **six-head CNN, AdamW, UPGrad** | 0.693 ± 0.006 | 0.848 ± 0.006 | 0.634 · 0.842 | 0.696 · 0.856 | 0.733 · 0.889 | 0.657 · 0.780 | 0.727 · 0.877 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **six-head CNN, AdamW, LS** | 0.500 · 0.574 | 0.481 · 0.962 | 0.515 · 0.490 | 0.523 · 0.715 |
| **six-head CNN, AdamW, MGDA** | 0.483 · 0.537 | 0.498 · 0.950 | 0.529 · 0.493 | 0.522 · 0.710 |
| **six-head CNN, AdamW, MGDA-GN** | 0.492 · 0.554 | 0.529 · 0.948 | 0.534 · 0.526 | 0.544 · 0.727 |
| **six-head CNN, AdamW, MGDA-LN** | 0.481 · 0.528 | 0.484 · 0.952 | 0.536 · 0.523 | 0.535 · 0.689 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.509 · 0.566 | 0.483 · 0.952 | 0.525 · 0.514 | 0.536 · 0.701 |
| **six-head CNN, AdamW, UPGrad** | 0.495 · 0.546 | 0.480 · 0.955 | 0.525 · 0.470 | 0.536 · 0.726 |
