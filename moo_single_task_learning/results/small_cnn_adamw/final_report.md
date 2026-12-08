# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `moo_single_task_learning/results/small_cnn_adamw`.

**What finished.**

- six-head CNN, AdamW, LS: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-GN: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-LN: 5 seeds × 5 folds
- six-head CNN, AdamW, MGDA-LGN: 5 seeds × 5 folds
- six-head CNN, AdamW, SVD-PGA: 5 seeds × 5 folds
- six-head CNN, AdamW, OSNMF-PGA: 5 seeds × 5 folds
- six-head CNN, AdamW, UPGrad: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.880 [0.868, 0.891] | 0.960 [0.956, 0.965] | 0.982 [0.980, 0.985] | 0.575 · 0.669 | 0.970 · 0.998 | 1.000 · 1.000 | 0.965 · 0.989 | 0.890 · 0.999 |
| **six-head CNN, AdamW, MGDA** | 0.888 [0.873, 0.902] | 0.956 [0.947, 0.964] | 0.982 [0.978, 0.986] | 0.670 · 0.743 | 0.965 · 0.996 | 0.985 · 0.998 | 0.915 · 0.961 | 0.905 · 0.987 |
| **six-head CNN, AdamW, MGDA-GN** | 0.832 [0.816, 0.848] | 0.927 [0.919, 0.936] | 0.967 [0.963, 0.971] | 0.550 · 0.606 | 0.925 · 0.998 | 0.980 · 0.996 | 0.980 · 0.999 | 0.725 · 0.966 |
| **six-head CNN, AdamW, MGDA-LN** | 0.845 [0.831, 0.859] | 0.945 [0.938, 0.952] | 0.976 [0.972, 0.979] | 0.540 · 0.634 | 0.925 · 0.994 | 0.970 · 0.998 | 0.995 · 0.997 | 0.795 · 0.985 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.863 [0.847, 0.877] | 0.940 [0.931, 0.948] | 0.972 [0.968, 0.976] | 0.650 · 0.666 | 0.860 · 0.966 | 0.975 · 0.998 | 0.930 · 0.974 | 0.900 · 0.992 |
| **six-head CNN, AdamW, SVD-PGA** | 0.859 [0.845, 0.873] | 0.936 [0.927, 0.945] | 0.964 [0.957, 0.971] | 0.595 · 0.643 | 0.925 · 0.975 | 0.985 · 0.995 | 0.980 · 0.995 | 0.810 · 0.896 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.864 [0.851, 0.878] | 0.932 [0.923, 0.940] | 0.969 [0.965, 0.974] | 0.565 · 0.613 | 0.950 · 0.998 | 0.985 · 0.997 | 0.995 · 0.994 | 0.825 · 0.971 |
| **six-head CNN, AdamW, UPGrad** | 0.897 [0.885, 0.908] | 0.964 [0.959, 0.969] | 0.983 [0.981, 0.986] | 0.580 · 0.624 | 0.990 · 1.000 | 1.000 · 1.000 | 0.980 · 0.995 | 0.935 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.622 [0.606, 0.639] | 0.495 [0.473, 0.520] | 0.675 [0.663, 0.688] | 0.646 · 0.576 | 0.693 · 0.638 | 0.549 · 0.531 | 0.546 · 0.222 | 0.689 · 0.440 |
| **six-head CNN, AdamW, MGDA** | 0.604 [0.590, 0.618] | 0.451 [0.433, 0.477] | 0.664 [0.652, 0.675] | 0.661 · 0.548 | 0.699 · 0.637 | 0.493 · 0.475 | 0.529 · 0.237 | 0.669 · 0.437 |
| **six-head CNN, AdamW, MGDA-GN** | 0.621 [0.609, 0.634] | 0.497 [0.476, 0.521] | 0.682 [0.670, 0.694] | 0.672 · 0.576 | 0.693 · 0.571 | 0.500 · 0.534 | 0.551 · 0.229 | 0.705 · 0.422 |
| **six-head CNN, AdamW, MGDA-LN** | 0.628 [0.613, 0.644] | 0.471 [0.457, 0.494] | 0.669 [0.656, 0.681] | 0.657 · 0.518 | 0.713 · 0.644 | 0.493 · 0.530 | 0.586 · 0.259 | 0.679 · 0.446 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.595 [0.581, 0.610] | 0.454 [0.435, 0.480] | 0.655 [0.642, 0.667] | 0.505 · 0.558 | 0.701 · 0.617 | 0.512 · 0.569 | 0.515 · 0.268 | 0.700 · 0.448 |
| **six-head CNN, AdamW, SVD-PGA** | 0.630 [0.613, 0.647] | 0.494 [0.470, 0.521] | 0.673 [0.658, 0.687] | 0.671 · 0.579 | 0.684 · 0.622 | 0.556 · 0.502 | 0.544 · 0.238 | 0.706 · 0.438 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.611 [0.597, 0.626] | 0.482 [0.459, 0.510] | 0.671 [0.659, 0.682] | 0.640 · 0.584 | 0.693 · 0.637 | 0.517 · 0.573 | 0.528 · 0.233 | 0.695 · 0.436 |
| **six-head CNN, AdamW, UPGrad** | 0.618 [0.605, 0.632] | 0.485 [0.465, 0.510] | 0.671 [0.659, 0.683] | 0.651 · 0.591 | 0.701 · 0.645 | 0.535 · 0.496 | 0.537 · 0.208 | 0.690 · 0.428 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.513 · 0.482 | 0.453 · 0.547 | 0.480 · 0.116 |
| **six-head CNN, AdamW, MGDA** | 0.506 · 0.559 | 0.419 · 0.462 | 0.491 · 0.118 |
| **six-head CNN, AdamW, MGDA-GN** | 0.525 · 0.530 | 0.450 · 0.530 | 0.496 · 0.124 |
| **six-head CNN, AdamW, MGDA-LN** | 0.526 · 0.480 | 0.486 · 0.504 | 0.504 · 0.116 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.544 · 0.524 | 0.427 · 0.481 | 0.511 · 0.144 |
| **six-head CNN, AdamW, SVD-PGA** | 0.514 · 0.481 | 0.453 · 0.555 | 0.506 · 0.119 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.507 · 0.492 | 0.432 · 0.524 | 0.497 · 0.125 |
| **six-head CNN, AdamW, UPGrad** | 0.504 · 0.494 | 0.437 · 0.531 | 0.484 · 0.117 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.697 [0.682, 0.712] | 0.480 [0.458, 0.504] | 0.748 [0.738, 0.759] | 0.751 · 0.570 | 0.783 · 0.625 | 0.565 · 0.522 | 0.636 · 0.210 | 0.763 · 0.436 |
| **six-head CNN, AdamW, MGDA** | 0.676 [0.663, 0.688] | 0.438 [0.419, 0.465] | 0.744 [0.734, 0.754] | 0.754 · 0.536 | 0.787 · 0.624 | 0.498 · 0.470 | 0.625 · 0.223 | 0.739 · 0.434 |
| **six-head CNN, AdamW, MGDA-GN** | 0.689 [0.677, 0.699] | 0.472 [0.452, 0.496] | 0.733 [0.721, 0.744] | 0.761 · 0.568 | 0.779 · 0.557 | 0.500 · 0.528 | 0.630 · 0.214 | 0.785 · 0.417 |
| **six-head CNN, AdamW, MGDA-LN** | 0.688 [0.674, 0.702] | 0.452 [0.437, 0.476] | 0.736 [0.724, 0.747] | 0.729 · 0.505 | 0.787 · 0.630 | 0.498 · 0.525 | 0.650 · 0.244 | 0.764 · 0.446 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.673 [0.659, 0.686] | 0.439 [0.419, 0.464] | 0.738 [0.727, 0.748] | 0.666 · 0.548 | 0.784 · 0.605 | 0.514 · 0.557 | 0.594 · 0.264 | 0.778 · 0.442 |
| **six-head CNN, AdamW, SVD-PGA** | 0.704 [0.689, 0.721] | 0.476 [0.453, 0.504] | 0.739 [0.726, 0.752] | 0.766 · 0.569 | 0.771 · 0.610 | 0.575 · 0.498 | 0.630 · 0.223 | 0.790 · 0.433 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.684 [0.670, 0.698] | 0.463 [0.441, 0.489] | 0.737 [0.727, 0.747] | 0.744 · 0.581 | 0.783 · 0.624 | 0.526 · 0.565 | 0.618 · 0.218 | 0.765 · 0.429 |
| **six-head CNN, AdamW, UPGrad** | 0.697 [0.684, 0.710] | 0.470 [0.451, 0.492] | 0.745 [0.736, 0.755] | 0.755 · 0.584 | 0.791 · 0.634 | 0.552 · 0.491 | 0.630 · 0.206 | 0.775 · 0.423 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.513 · 0.482 | 0.498 · 0.004 | 0.453 · 0.547 | 0.480 · 0.116 |
| **six-head CNN, AdamW, MGDA** | 0.506 · 0.559 | 0.496 · 0.004 | 0.419 · 0.462 | 0.491 · 0.118 |
| **six-head CNN, AdamW, MGDA-GN** | 0.525 · 0.530 | 0.494 · 0.004 | 0.450 · 0.530 | 0.496 · 0.124 |
| **six-head CNN, AdamW, MGDA-LN** | 0.526 · 0.480 | 0.476 · 0.004 | 0.486 · 0.504 | 0.504 · 0.116 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.544 · 0.524 | 0.488 · 0.005 | 0.427 · 0.481 | 0.511 · 0.144 |
| **six-head CNN, AdamW, SVD-PGA** | 0.514 · 0.481 | 0.496 · 0.004 | 0.453 · 0.555 | 0.506 · 0.119 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.507 · 0.492 | 0.488 · 0.004 | 0.432 · 0.524 | 0.497 · 0.125 |
| **six-head CNN, AdamW, UPGrad** | 0.504 · 0.494 | 0.498 · 0.005 | 0.437 · 0.531 | 0.484 · 0.117 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.686 [0.672, 0.700] | 0.843 [0.837, 0.850] | 0.754 [0.744, 0.763] | 0.652 · 0.830 | 0.686 · 0.865 | 0.714 · 0.909 | 0.683 · 0.782 | 0.710 · 0.873 |
| **six-head CNN, AdamW, MGDA** | 0.684 [0.672, 0.698] | 0.836 [0.828, 0.845] | 0.750 [0.741, 0.760] | 0.638 · 0.845 | 0.684 · 0.850 | 0.727 · 0.908 | 0.685 · 0.782 | 0.698 · 0.875 |
| **six-head CNN, AdamW, MGDA-GN** | 0.691 [0.673, 0.707] | 0.846 [0.838, 0.855] | 0.755 [0.744, 0.766] | 0.689 · 0.870 | 0.673 · 0.846 | 0.729 · 0.899 | 0.673 · 0.791 | 0.703 · 0.869 |
| **six-head CNN, AdamW, MGDA-LN** | 0.693 [0.682, 0.705] | 0.852 [0.845, 0.861] | 0.765 [0.756, 0.775] | 0.659 · 0.862 | 0.676 · 0.850 | 0.776 · 0.901 | 0.677 · 0.794 | 0.690 · 0.878 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.697 [0.683, 0.711] | 0.848 [0.840, 0.857] | 0.758 [0.748, 0.767] | 0.711 · 0.877 | 0.684 · 0.859 | 0.724 · 0.912 | 0.675 · 0.785 | 0.696 · 0.876 |
| **six-head CNN, AdamW, SVD-PGA** | 0.703 [0.690, 0.717] | 0.857 [0.851, 0.864] | 0.769 [0.759, 0.779] | 0.682 · 0.876 | 0.683 · 0.848 | 0.768 · 0.914 | 0.690 · 0.814 | 0.701 · 0.875 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.695 [0.683, 0.707] | 0.850 [0.842, 0.860] | 0.767 [0.758, 0.776] | 0.691 · 0.875 | 0.688 · 0.844 | 0.709 · 0.897 | 0.667 · 0.791 | 0.724 · 0.875 |
| **six-head CNN, AdamW, UPGrad** | 0.709 [0.694, 0.722] | 0.849 [0.843, 0.857] | 0.761 [0.752, 0.769] | 0.716 · 0.852 | 0.684 · 0.864 | 0.749 · 0.909 | 0.671 · 0.778 | 0.723 · 0.879 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.482 · 0.547 | 0.549 · 0.946 | 0.497 · 0.343 | 0.493 · 0.681 |
| **six-head CNN, AdamW, MGDA** | 0.481 · 0.537 | 0.498 · 0.953 | 0.517 · 0.420 | 0.505 · 0.656 |
| **six-head CNN, AdamW, MGDA-GN** | 0.479 · 0.532 | 0.498 · 0.954 | 0.533 · 0.402 | 0.524 · 0.666 |
| **six-head CNN, AdamW, MGDA-LN** | 0.464 · 0.566 | 0.496 · 0.950 | 0.517 · 0.409 | 0.516 · 0.709 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.532 · 0.568 | 0.498 · 0.952 | 0.519 · 0.413 | 0.481 · 0.658 |
| **six-head CNN, AdamW, SVD-PGA** | 0.491 · 0.585 | 0.496 · 0.955 | 0.531 · 0.393 | 0.529 · 0.714 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.505 · 0.573 | 0.494 · 0.943 | 0.534 · 0.435 | 0.491 · 0.720 |
| **six-head CNN, AdamW, UPGrad** | 0.547 · 0.581 | 0.496 · 0.946 | 0.517 · 0.374 | 0.514 · 0.686 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.580 [0.562, 0.596] | 0.637 [0.621, 0.657] | 0.641 [0.628, 0.653] | 0.568 · 0.707 | 0.579 · 0.638 | 0.573 · 0.783 | 0.567 · 0.551 | 0.642 · 0.572 |
| **six-head CNN, AdamW, MGDA** | 0.594 [0.577, 0.610] | 0.622 [0.603, 0.644] | 0.638 [0.625, 0.652] | 0.576 · 0.703 | 0.578 · 0.614 | 0.602 · 0.789 | 0.574 · 0.543 | 0.663 · 0.647 |
| **six-head CNN, AdamW, MGDA-GN** | 0.587 [0.566, 0.607] | 0.628 [0.610, 0.650] | 0.638 [0.621, 0.655] | 0.606 · 0.731 | 0.590 · 0.615 | 0.598 · 0.781 | 0.538 · 0.559 | 0.625 · 0.571 |
| **six-head CNN, AdamW, MGDA-LN** | 0.599 [0.585, 0.613] | 0.658 [0.640, 0.680] | 0.657 [0.643, 0.671] | 0.579 · 0.733 | 0.571 · 0.652 | 0.692 · 0.785 | 0.568 · 0.596 | 0.603 · 0.618 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.607 [0.589, 0.625] | 0.631 [0.612, 0.655] | 0.642 [0.627, 0.657] | 0.664 · 0.757 | 0.578 · 0.619 | 0.606 · 0.786 | 0.568 · 0.542 | 0.621 · 0.606 |
| **six-head CNN, AdamW, SVD-PGA** | 0.613 [0.597, 0.629] | 0.663 [0.644, 0.684] | 0.659 [0.644, 0.674] | 0.611 · 0.758 | 0.585 · 0.614 | 0.680 · 0.798 | 0.581 · 0.607 | 0.616 · 0.605 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.585 [0.569, 0.601] | 0.665 [0.649, 0.683] | 0.660 [0.645, 0.674] | 0.613 · 0.747 | 0.596 · 0.671 | 0.561 · 0.808 | 0.524 · 0.579 | 0.630 · 0.590 |
| **six-head CNN, AdamW, UPGrad** | 0.621 [0.603, 0.638] | 0.645 [0.628, 0.665] | 0.646 [0.633, 0.659] | 0.668 · 0.722 | 0.578 · 0.634 | 0.654 · 0.770 | 0.538 · 0.554 | 0.664 · 0.603 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.482 · 0.547 | 0.497 · 0.343 | 0.493 · 0.681 |
| **six-head CNN, AdamW, MGDA** | 0.481 · 0.537 | 0.517 · 0.420 | 0.505 · 0.656 |
| **six-head CNN, AdamW, MGDA-GN** | 0.479 · 0.532 | 0.533 · 0.402 | 0.524 · 0.666 |
| **six-head CNN, AdamW, MGDA-LN** | 0.464 · 0.566 | 0.517 · 0.409 | 0.516 · 0.709 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.532 · 0.568 | 0.519 · 0.413 | 0.481 · 0.658 |
| **six-head CNN, AdamW, SVD-PGA** | 0.491 · 0.585 | 0.531 · 0.393 | 0.529 · 0.714 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.505 · 0.573 | 0.534 · 0.435 | 0.491 · 0.720 |
| **six-head CNN, AdamW, UPGrad** | 0.547 · 0.581 | 0.517 · 0.374 | 0.514 · 0.686 |
