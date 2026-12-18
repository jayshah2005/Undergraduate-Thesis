# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998`.

**What finished.**

- six-head CNN, SGD, LS: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA-GN: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA-LN: 5 seeds × 5 folds
- six-head CNN, SGD, MGDA-LGN: 5 seeds × 5 folds
- six-head CNN, SGD, UPGrad: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.899 ± 0.010 | 0.951 ± 0.016 | 0.612 · 0.667 | 0.973 · 0.989 | 0.989 · 1.000 | 0.974 · 0.988 | 0.945 · 0.998 |
| **six-head CNN, SGD, MGDA** | 0.882 ± 0.014 | 0.937 ± 0.016 | 0.620 · 0.662 | 0.912 · 0.988 | 0.988 · 0.998 | 0.914 · 0.943 | 0.978 · 0.998 |
| **six-head CNN, SGD, MGDA-GN** | 0.882 ± 0.009 | 0.946 ± 0.010 | 0.622 · 0.664 | 0.925 · 0.979 | 0.990 · 0.999 | 0.934 · 0.970 | 0.937 · 0.997 |
| **six-head CNN, SGD, MGDA-LN** | 0.869 ± 0.021 | 0.945 ± 0.011 | 0.569 · 0.642 | 0.938 · 0.989 | 0.968 · 0.997 | 0.932 · 0.968 | 0.940 · 0.992 |
| **six-head CNN, SGD, MGDA-LGN** | 0.876 ± 0.009 | 0.944 ± 0.007 | 0.592 · 0.664 | 0.933 · 0.987 | 0.986 · 0.999 | 0.924 · 0.966 | 0.945 · 0.995 |
| **six-head CNN, SGD, UPGrad** | 0.895 ± 0.011 | 0.966 ± 0.009 | 0.604 · 0.697 | 0.949 · 0.997 | 0.989 · 0.999 | 0.976 · 0.996 | 0.955 · 0.999 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.755 ± 0.012 | 0.467 ± 0.034 | 0.746 · 0.540 | 0.797 · 0.597 | 0.797 · 0.523 | 0.630 · 0.246 | 0.787 · 0.441 |
| **six-head CNN, SGD, MGDA** | 0.713 ± 0.019 | 0.401 ± 0.027 | 0.659 · 0.530 | 0.756 · 0.555 | 0.784 · 0.501 | 0.623 · 0.241 | 0.761 · 0.416 |
| **six-head CNN, SGD, MGDA-GN** | 0.745 ± 0.011 | 0.398 ± 0.016 | 0.719 · 0.499 | 0.775 · 0.559 | 0.805 · 0.513 | 0.630 · 0.236 | 0.786 · 0.418 |
| **six-head CNN, SGD, MGDA-LN** | 0.731 ± 0.015 | 0.423 ± 0.024 | 0.687 · 0.513 | 0.788 · 0.592 | 0.771 · 0.516 | 0.633 · 0.203 | 0.782 · 0.433 |
| **six-head CNN, SGD, MGDA-LGN** | 0.749 ± 0.006 | 0.401 ± 0.015 | 0.742 · 0.511 | 0.769 · 0.588 | 0.800 · 0.540 | 0.636 · 0.227 | 0.787 · 0.430 |
| **six-head CNN, SGD, UPGrad** | 0.746 ± 0.010 | 0.430 ± 0.027 | 0.710 · 0.509 | 0.796 · 0.610 | 0.803 · 0.541 | 0.616 · 0.227 | 0.779 · 0.443 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.505 · 0.407 | 0.498 · 0.005 | 0.503 · 0.522 | 0.495 · 0.118 |
| **six-head CNN, SGD, MGDA** | 0.489 · 0.373 | 0.495 · 0.004 | 0.473 · 0.444 | 0.507 · 0.157 |
| **six-head CNN, SGD, MGDA-GN** | 0.500 · 0.361 | 0.492 · 0.004 | 0.477 · 0.450 | 0.519 · 0.164 |
| **six-head CNN, SGD, MGDA-LN** | 0.504 · 0.374 | 0.496 · 0.004 | 0.475 · 0.484 | 0.506 · 0.164 |
| **six-head CNN, SGD, MGDA-LGN** | 0.505 · 0.372 | 0.494 · 0.004 | 0.483 · 0.440 | 0.515 · 0.178 |
| **six-head CNN, SGD, UPGrad** | 0.498 · 0.407 | 0.485 · 0.004 | 0.491 · 0.468 | 0.519 · 0.135 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.692 ± 0.006 | 0.845 ± 0.006 | 0.675 · 0.822 | 0.675 · 0.861 | 0.727 · 0.908 | 0.661 · 0.779 | 0.729 · 0.879 |
| **six-head CNN, SGD, MGDA** | 0.699 ± 0.008 | 0.841 ± 0.004 | 0.672 · 0.816 | 0.678 · 0.848 | 0.772 · 0.908 | 0.655 · 0.776 | 0.734 · 0.877 |
| **six-head CNN, SGD, MGDA-GN** | 0.697 ± 0.008 | 0.838 ± 0.002 | 0.647 · 0.816 | 0.665 · 0.845 | 0.773 · 0.906 | 0.662 · 0.784 | 0.747 · 0.874 |
| **six-head CNN, SGD, MGDA-LN** | 0.689 ± 0.010 | 0.843 ± 0.004 | 0.626 · 0.805 | 0.681 · 0.856 | 0.751 · 0.909 | 0.663 · 0.775 | 0.724 · 0.878 |
| **six-head CNN, SGD, MGDA-LGN** | 0.695 ± 0.004 | 0.839 ± 0.008 | 0.660 · 0.814 | 0.662 · 0.851 | 0.769 · 0.908 | 0.656 · 0.776 | 0.739 · 0.874 |
| **six-head CNN, SGD, UPGrad** | 0.690 ± 0.011 | 0.849 ± 0.004 | 0.612 · 0.825 | 0.681 · 0.859 | 0.757 · 0.908 | 0.671 · 0.796 | 0.730 · 0.874 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.502 · 0.566 | 0.517 · 0.956 | 0.507 · 0.418 | 0.478 · 0.674 |
| **six-head CNN, SGD, MGDA** | 0.491 · 0.539 | 0.544 · 0.967 | 0.528 · 0.464 | 0.499 · 0.666 |
| **six-head CNN, SGD, MGDA-GN** | 0.498 · 0.574 | 0.555 · 0.961 | 0.525 · 0.470 | 0.494 · 0.641 |
| **six-head CNN, SGD, MGDA-LN** | 0.492 · 0.563 | 0.526 · 0.966 | 0.539 · 0.461 | 0.497 · 0.680 |
| **six-head CNN, SGD, MGDA-LGN** | 0.495 · 0.573 | 0.538 · 0.961 | 0.517 · 0.456 | 0.494 · 0.659 |
| **six-head CNN, SGD, UPGrad** | 0.500 · 0.552 | 0.503 · 0.966 | 0.519 · 0.453 | 0.499 · 0.672 |
