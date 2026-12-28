# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998`.

**What finished.**

- six-head CNN, SGD, LS: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA-GN: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA-LN: in progress (23 of 25 fold files so far)

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.870 ± 0.020 | 0.911 ± 0.022 | 0.610 · 0.681 | 0.923 · 0.979 | 0.989 · 0.997 | 0.953 · 0.959 | 0.875 · 0.961 |
| **six-head CNN, SGD, MGDA** | 0.862 ± 0.022 | 0.912 ± 0.034 | 0.634 · 0.691 | 0.880 · 0.946 | 0.978 · 0.995 | 0.920 · 0.959 | 0.899 · 0.987 |
| **six-head CNN, SGD, MGDA-GN** | 0.876 ± 0.008 | 0.925 ± 0.022 | 0.611 · 0.665 | 0.921 · 0.983 | 0.977 · 0.996 | 0.931 · 0.970 | 0.939 · 0.978 |
| **six-head CNN, SGD, MGDA-LN** | in progress (23 fold files, 5 of 5 folds) |  |  |  |  |  |  |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.746 ± 0.008 | 0.453 ± 0.027 | 0.749 · 0.533 | 0.787 · 0.610 | 0.796 · 0.478 | 0.623 · 0.258 | 0.747 · 0.455 |
| **six-head CNN, SGD, MGDA** | 0.659 ± 0.015 | 0.418 ± 0.027 | 0.541 · 0.528 | 0.754 · 0.611 | 0.720 · 0.455 | 0.612 · 0.264 | 0.714 · 0.434 |
| **six-head CNN, SGD, MGDA-GN** | 0.718 ± 0.010 | 0.423 ± 0.033 | 0.644 · 0.523 | 0.783 · 0.585 | 0.791 · 0.514 | 0.623 · 0.241 | 0.781 · 0.433 |
| **six-head CNN, SGD, MGDA-LN** | in progress (23 fold files, 5 of 5 folds) |  |  |  |  |  |  |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.497 · 0.439 | 0.494 · 0.005 | 0.490 · 0.503 | 0.518 · 0.140 |
| **six-head CNN, SGD, MGDA** | 0.447 · 0.397 | 0.499 · 0.004 | 0.473 · 0.471 | 0.498 · 0.144 |
| **six-head CNN, SGD, MGDA-GN** | 0.489 · 0.414 | 0.497 · 0.005 | 0.477 · 0.455 | 0.508 · 0.166 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.691 ± 0.010 | 0.848 ± 0.004 | 0.632 · 0.830 | 0.680 · 0.869 | 0.772 · 0.912 | 0.660 · 0.777 | 0.724 · 0.871 |
| **six-head CNN, SGD, MGDA** | 0.677 ± 0.014 | 0.836 ± 0.013 | 0.660 · 0.827 | 0.666 · 0.837 | 0.765 · 0.901 | 0.610 · 0.765 | 0.719 · 0.873 |
| **six-head CNN, SGD, MGDA-GN** | 0.698 ± 0.010 | 0.844 ± 0.010 | 0.640 · 0.814 | 0.680 · 0.850 | 0.757 · 0.885 | 0.656 · 0.782 | 0.744 · 0.874 |
| **six-head CNN, SGD, MGDA-LN** | in progress (23 fold files, 5 of 5 folds) |  |  |  |  |  |  |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.484 · 0.525 | 0.505 · 0.958 | 0.524 · 0.444 | 0.500 · 0.693 |
| **six-head CNN, SGD, MGDA** | 0.480 · 0.517 | 0.565 · 0.969 | 0.508 · 0.421 | 0.495 · 0.670 |
| **six-head CNN, SGD, MGDA-GN** | 0.507 · 0.559 | 0.537 · 0.965 | 0.538 · 0.475 | 0.491 · 0.657 |
