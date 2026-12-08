# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.03_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, MGDA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.851 [0.832, 0.870] | 0.910 [0.894, 0.927] | 0.966 [0.960, 0.971] | 0.700 · 0.746 | 0.870 · 0.946 | 0.965 · 0.987 | 0.820 · 0.895 | 0.900 · 0.969 |
| **six-head CNN, SGD, MGDA** | 0.854 [0.838, 0.870] | 0.858 [0.841, 0.880] | 0.946 [0.939, 0.953] | 0.570 · 0.647 | 0.875 · 0.932 | 0.965 · 0.997 | 0.955 · 0.990 | 0.905 · 0.961 |
| **six-head CNN, SGD, MGDA-GN** | 0.861 [0.843, 0.877] | 0.870 [0.852, 0.890] | 0.947 [0.938, 0.956] | 0.645 · 0.644 | 0.890 · 0.978 | 0.960 · 0.990 | 0.935 · 0.983 | 0.875 · 0.971 |
| **six-head CNN, SGD, MGDA-LN** | 0.829 [0.814, 0.844] | 0.851 [0.833, 0.872] | 0.922 [0.914, 0.930] | 0.665 · 0.698 | 0.880 · 0.968 | 0.970 · 0.993 | 0.780 · 0.957 | 0.850 · 0.928 |
| **six-head CNN, SGD, MGDA-LGN** | 0.822 [0.804, 0.840] | 0.874 [0.857, 0.893] | 0.945 [0.936, 0.954] | 0.510 · 0.666 | 0.895 · 0.946 | 0.990 · 0.998 | 0.900 · 0.924 | 0.815 · 0.957 |
| **six-head CNN, SGD, SVD-PGA** | 0.853 [0.836, 0.870] | 0.919 [0.906, 0.933] | 0.967 [0.960, 0.972] | 0.630 · 0.655 | 0.940 · 0.993 | 0.980 · 1.000 | 0.925 · 0.955 | 0.790 · 0.929 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.870 [0.855, 0.885] | 0.924 [0.910, 0.938] | 0.972 [0.967, 0.977] | 0.715 · 0.690 | 0.920 · 0.973 | 0.930 · 0.990 | 0.835 · 0.950 | 0.950 · 0.989 |
| **six-head CNN, SGD, UPGrad** | 0.871 [0.856, 0.885] | 0.898 [0.883, 0.914] | 0.955 [0.950, 0.961] | 0.690 · 0.717 | 0.915 · 0.976 | 0.985 · 0.995 | 0.860 · 0.910 | 0.905 · 0.956 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.609 [0.591, 0.627] | 0.454 [0.439, 0.479] | 0.654 [0.639, 0.668] | 0.672 · 0.574 | 0.640 · 0.645 | 0.500 · 0.599 | 0.564 · 0.301 | 0.672 · 0.428 |
| **six-head CNN, SGD, MGDA** | 0.613 [0.599, 0.625] | 0.510 [0.483, 0.542] | 0.684 [0.672, 0.696] | 0.499 · 0.564 | 0.701 · 0.645 | 0.500 · 0.486 | 0.523 · 0.289 | 0.580 · 0.428 |
| **six-head CNN, SGD, MGDA-GN** | 0.631 [0.621, 0.640] | 0.505 [0.476, 0.538] | 0.661 [0.648, 0.673] | 0.669 · 0.510 | 0.691 · 0.667 | 0.500 · 0.421 | 0.515 · 0.254 | 0.695 · 0.525 |
| **six-head CNN, SGD, MGDA-LN** | 0.609 [0.591, 0.625] | 0.456 [0.437, 0.478] | 0.645 [0.629, 0.660] | 0.539 · 0.577 | 0.701 · 0.529 | 0.594 · 0.502 | 0.546 · 0.219 | 0.649 · 0.399 |
| **six-head CNN, SGD, MGDA-LGN** | 0.681 [0.664, 0.696] | 0.482 [0.462, 0.510] | 0.691 [0.675, 0.706] | 0.630 · 0.498 | 0.701 · 0.636 | 0.708 · 0.573 | 0.520 · 0.230 | 0.703 · 0.439 |
| **six-head CNN, SGD, SVD-PGA** | 0.638 [0.622, 0.654] | 0.470 [0.451, 0.497] | 0.667 [0.654, 0.679] | 0.686 · 0.508 | 0.701 · 0.644 | 0.523 · 0.504 | 0.578 · 0.237 | 0.684 · 0.452 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.633 [0.620, 0.646] | 0.498 [0.483, 0.519] | 0.675 [0.664, 0.685] | 0.672 · 0.524 | 0.697 · 0.650 | 0.521 · 0.567 | 0.570 · 0.242 | 0.697 · 0.449 |
| **six-head CNN, SGD, UPGrad** | 0.630 [0.609, 0.650] | 0.490 [0.464, 0.524] | 0.673 [0.655, 0.691] | 0.692 · 0.601 | 0.680 · 0.629 | 0.547 · 0.520 | 0.547 · 0.269 | 0.685 · 0.469 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.496 · 0.460 | 0.486 · 0.568 | 0.552 · 0.157 |
| **six-head CNN, SGD, MGDA** | 0.606 · 0.533 | 0.537 · 0.557 | 0.543 · 0.171 |
| **six-head CNN, SGD, MGDA-GN** | 0.512 · 0.498 | 0.538 · 0.569 | 0.504 · 0.147 |
| **six-head CNN, SGD, MGDA-LN** | 0.508 · 0.407 | 0.466 · 0.532 | 0.488 · 0.110 |
| **six-head CNN, SGD, MGDA-LGN** | 0.573 · 0.447 | 0.561 · 0.524 | 0.501 · 0.124 |
| **six-head CNN, SGD, SVD-PGA** | 0.514 · 0.395 | 0.509 · 0.518 | 0.496 · 0.124 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.509 · 0.405 | 0.509 · 0.570 | 0.491 · 0.144 |
| **six-head CNN, SGD, UPGrad** | 0.500 · 0.502 | 0.479 · 0.535 | 0.496 · 0.107 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.676 [0.660, 0.691] | 0.445 [0.430, 0.471] | 0.751 [0.740, 0.762] | 0.779 · 0.572 | 0.715 · 0.640 | 0.500 · 0.594 | 0.629 · 0.298 | 0.762 · 0.428 |
| **six-head CNN, SGD, MGDA** | 0.655 [0.642, 0.668] | 0.490 [0.465, 0.523] | 0.751 [0.739, 0.761] | 0.640 · 0.560 | 0.780 · 0.635 | 0.500 · 0.478 | 0.527 · 0.277 | 0.616 · 0.419 |
| **six-head CNN, SGD, MGDA-GN** | 0.665 [0.655, 0.674] | 0.467 [0.438, 0.501] | 0.710 [0.698, 0.721] | 0.616 · 0.419 | 0.788 · 0.660 | 0.500 · 0.387 | 0.562 · 0.240 | 0.778 · 0.521 |
| **six-head CNN, SGD, MGDA-LN** | 0.672 [0.654, 0.689] | 0.387 [0.368, 0.412] | 0.711 [0.695, 0.726] | 0.648 · 0.553 | 0.758 · 0.515 | 0.617 · 0.499 | 0.590 · 0.155 | 0.740 · 0.399 |
| **six-head CNN, SGD, MGDA-LGN** | 0.686 [0.670, 0.703] | 0.409 [0.387, 0.440] | 0.713 [0.697, 0.728] | 0.626 · 0.382 | 0.780 · 0.624 | 0.621 · 0.413 | 0.556 · 0.214 | 0.712 · 0.425 |
| **six-head CNN, SGD, SVD-PGA** | 0.689 [0.673, 0.705] | 0.445 [0.426, 0.471] | 0.726 [0.712, 0.740] | 0.773 · 0.496 | 0.769 · 0.630 | 0.538 · 0.482 | 0.591 · 0.209 | 0.767 · 0.442 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.689 [0.676, 0.702] | 0.466 [0.449, 0.487] | 0.724 [0.713, 0.735] | 0.736 · 0.502 | 0.758 · 0.618 | 0.523 · 0.398 | 0.635 · 0.230 | 0.783 · 0.445 |
| **six-head CNN, SGD, UPGrad** | 0.680 [0.660, 0.700] | 0.464 [0.438, 0.499] | 0.728 [0.711, 0.743] | 0.762 · 0.593 | 0.763 · 0.622 | 0.511 · 0.351 | 0.627 · 0.264 | 0.731 · 0.454 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.496 · 0.460 | 0.498 · 0.006 | 0.486 · 0.568 | 0.552 · 0.157 |
| **six-head CNN, SGD, MGDA** | 0.606 · 0.533 | 0.476 · 0.004 | 0.537 · 0.557 | 0.543 · 0.171 |
| **six-head CNN, SGD, MGDA-GN** | 0.512 · 0.498 | 0.416 · 0.008 | 0.538 · 0.569 | 0.504 · 0.147 |
| **six-head CNN, SGD, MGDA-LN** | 0.508 · 0.407 | 0.422 · 0.004 | 0.466 · 0.532 | 0.488 · 0.110 |
| **six-head CNN, SGD, MGDA-LGN** | 0.573 · 0.447 | 0.821 · 0.020 | 0.561 · 0.524 | 0.501 · 0.124 |
| **six-head CNN, SGD, SVD-PGA** | 0.514 · 0.395 | 0.448 · 0.005 | 0.509 · 0.518 | 0.496 · 0.124 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.509 · 0.405 | 0.462 · 0.011 | 0.509 · 0.570 | 0.491 · 0.144 |
| **six-head CNN, SGD, UPGrad** | 0.500 · 0.502 | 0.434 · 0.028 | 0.479 · 0.535 | 0.496 · 0.107 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.683 [0.667, 0.699] | 0.838 [0.827, 0.849] | 0.739 [0.726, 0.752] | 0.681 · 0.867 | 0.647 · 0.840 | 0.759 · 0.898 | 0.667 · 0.797 | 0.680 · 0.836 |
| **six-head CNN, SGD, MGDA** | 0.679 [0.664, 0.695] | 0.845 [0.836, 0.854] | 0.751 [0.738, 0.765] | 0.595 · 0.852 | 0.675 · 0.836 | 0.732 · 0.907 | 0.667 · 0.781 | 0.686 · 0.873 |
| **six-head CNN, SGD, MGDA-GN** | 0.682 [0.669, 0.696] | 0.841 [0.833, 0.850] | 0.757 [0.747, 0.768] | 0.647 · 0.834 | 0.686 · 0.855 | 0.732 · 0.905 | 0.629 · 0.783 | 0.727 · 0.856 |
| **six-head CNN, SGD, MGDA-LN** | 0.691 [0.677, 0.704] | 0.830 [0.822, 0.841] | 0.748 [0.735, 0.760] | 0.579 · 0.788 | 0.677 · 0.864 | 0.719 · 0.896 | 0.648 · 0.777 | 0.746 · 0.849 |
| **six-head CNN, SGD, MGDA-LGN** | 0.682 [0.665, 0.698] | 0.830 [0.820, 0.841] | 0.738 [0.724, 0.752] | 0.598 · 0.796 | 0.691 · 0.859 | 0.720 · 0.866 | 0.644 · 0.776 | 0.720 · 0.874 |
| **six-head CNN, SGD, SVD-PGA** | 0.682 [0.669, 0.696] | 0.821 [0.810, 0.833] | 0.740 [0.728, 0.753] | 0.675 · 0.836 | 0.703 · 0.861 | 0.740 · 0.902 | 0.660 · 0.757 | 0.658 · 0.771 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.685 [0.669, 0.702] | 0.844 [0.836, 0.852] | 0.759 [0.747, 0.770] | 0.562 · 0.818 | 0.688 · 0.849 | 0.770 · 0.885 | 0.646 · 0.789 | 0.690 · 0.872 |
| **six-head CNN, SGD, UPGrad** | 0.700 [0.686, 0.715] | 0.845 [0.837, 0.853] | 0.754 [0.742, 0.766] | 0.637 · 0.852 | 0.701 · 0.866 | 0.779 · 0.910 | 0.679 · 0.790 | 0.706 · 0.884 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.465 · 0.512 | 0.483 · 0.966 | 0.535 · 0.445 | 0.517 · 0.684 |
| **six-head CNN, SGD, MGDA** | 0.506 · 0.532 | 0.545 · 0.967 | 0.549 · 0.457 | 0.478 · 0.652 |
| **six-head CNN, SGD, MGDA-GN** | 0.496 · 0.566 | 0.565 · 0.945 | 0.503 · 0.413 | 0.511 · 0.685 |
| **six-head CNN, SGD, MGDA-LN** | 0.527 · 0.602 | 0.599 · 0.938 | 0.551 · 0.434 | 0.533 · 0.687 |
| **six-head CNN, SGD, MGDA-LGN** | 0.527 · 0.584 | 0.510 · 0.945 | 0.522 · 0.420 | 0.513 · 0.693 |
| **six-head CNN, SGD, SVD-PGA** | 0.505 · 0.539 | 0.531 · 0.944 | 0.527 · 0.446 | 0.501 · 0.692 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.498 · 0.553 | 0.496 · 0.950 | 0.573 · 0.473 | 0.522 · 0.752 |
| **six-head CNN, SGD, UPGrad** | 0.507 · 0.532 | 0.498 · 0.954 | 0.543 · 0.433 | 0.530 · 0.697 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.590 [0.571, 0.608] | 0.634 [0.609, 0.660] | 0.629 [0.611, 0.646] | 0.600 · 0.722 | 0.552 · 0.645 | 0.669 · 0.760 | 0.555 · 0.563 | 0.597 · 0.617 |
| **six-head CNN, SGD, MGDA** | 0.596 [0.577, 0.616] | 0.625 [0.603, 0.651] | 0.640 [0.620, 0.658] | 0.578 · 0.716 | 0.566 · 0.584 | 0.618 · 0.753 | 0.547 · 0.539 | 0.607 · 0.610 |
| **six-head CNN, SGD, MGDA-GN** | 0.574 [0.559, 0.589] | 0.645 [0.626, 0.670] | 0.652 [0.638, 0.666] | 0.591 · 0.730 | 0.579 · 0.602 | 0.618 · 0.768 | 0.468 · 0.514 | 0.615 · 0.580 |
| **six-head CNN, SGD, MGDA-LN** | 0.612 [0.596, 0.628] | 0.642 [0.623, 0.666] | 0.644 [0.627, 0.661] | 0.553 · 0.659 | 0.576 · 0.676 | 0.688 · 0.732 | 0.488 · 0.544 | 0.638 · 0.632 |
| **six-head CNN, SGD, MGDA-LGN** | 0.591 [0.573, 0.610] | 0.641 [0.619, 0.665] | 0.639 [0.621, 0.658] | 0.601 · 0.712 | 0.584 · 0.641 | 0.607 · 0.701 | 0.481 · 0.515 | 0.618 · 0.645 |
| **six-head CNN, SGD, SVD-PGA** | 0.603 [0.586, 0.620] | 0.638 [0.620, 0.661] | 0.643 [0.626, 0.659] | 0.598 · 0.722 | 0.629 · 0.605 | 0.636 · 0.780 | 0.532 · 0.530 | 0.666 · 0.631 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.606 [0.588, 0.625] | 0.673 [0.657, 0.691] | 0.659 [0.642, 0.675] | 0.549 · 0.747 | 0.584 · 0.551 | 0.695 · 0.807 | 0.490 · 0.524 | 0.615 · 0.598 |
| **six-head CNN, SGD, UPGrad** | 0.616 [0.598, 0.634] | 0.638 [0.617, 0.665] | 0.641 [0.624, 0.657] | 0.570 · 0.687 | 0.613 · 0.658 | 0.699 · 0.753 | 0.553 · 0.548 | 0.656 · 0.662 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.465 · 0.512 | 0.535 · 0.445 | 0.517 · 0.684 |
| **six-head CNN, SGD, MGDA** | 0.506 · 0.532 | 0.549 · 0.457 | 0.478 · 0.652 |
| **six-head CNN, SGD, MGDA-GN** | 0.496 · 0.566 | 0.503 · 0.413 | 0.511 · 0.685 |
| **six-head CNN, SGD, MGDA-LN** | 0.527 · 0.602 | 0.551 · 0.434 | 0.533 · 0.687 |
| **six-head CNN, SGD, MGDA-LGN** | 0.527 · 0.584 | 0.522 · 0.420 | 0.513 · 0.693 |
| **six-head CNN, SGD, SVD-PGA** | 0.505 · 0.539 | 0.527 · 0.446 | 0.501 · 0.692 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.498 · 0.553 | 0.573 · 0.473 | 0.522 · 0.752 |
| **six-head CNN, SGD, UPGrad** | 0.507 · 0.532 | 0.543 · 0.433 | 0.530 · 0.697 |
