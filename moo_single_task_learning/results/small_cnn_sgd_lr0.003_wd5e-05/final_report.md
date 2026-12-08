# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.892 [0.878, 0.905] | 0.927 [0.912, 0.942] | 0.969 [0.963, 0.974] | 0.645 · 0.626 | 0.965 · 0.998 | 0.995 · 1.000 | 0.960 · 0.962 | 0.895 · 0.943 |
| **six-head CNN, SGD, MGDA** | 0.860 [0.846, 0.874] | 0.932 [0.923, 0.942] | 0.970 [0.965, 0.974] | 0.595 · 0.638 | 0.935 · 0.987 | 0.990 · 0.998 | 0.830 · 0.926 | 0.950 · 0.995 |
| **six-head CNN, SGD, MGDA-GN** | 0.888 [0.873, 0.902] | 0.964 [0.958, 0.969] | 0.985 [0.982, 0.987] | 0.590 · 0.656 | 0.945 · 0.992 | 0.990 · 1.000 | 0.950 · 0.991 | 0.965 · 1.000 |
| **six-head CNN, SGD, MGDA-LN** | 0.889 [0.876, 0.902] | 0.935 [0.922, 0.948] | 0.972 [0.967, 0.977] | 0.640 · 0.639 | 0.910 · 0.961 | 0.995 · 1.000 | 0.970 · 0.988 | 0.930 · 0.973 |
| **six-head CNN, SGD, MGDA-LGN** | 0.871 [0.856, 0.885] | 0.936 [0.926, 0.946] | 0.970 [0.965, 0.975] | 0.615 · 0.643 | 0.910 · 0.986 | 0.985 · 0.998 | 0.935 · 0.970 | 0.910 · 0.970 |
| **six-head CNN, SGD, SVD-PGA** | 0.882 [0.868, 0.895] | 0.928 [0.917, 0.938] | 0.972 [0.968, 0.976] | 0.585 · 0.633 | 0.990 · 0.999 | 0.995 · 0.998 | 0.915 · 0.962 | 0.925 · 0.987 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.886 [0.872, 0.900] | 0.944 [0.935, 0.953] | 0.975 [0.970, 0.979] | 0.590 · 0.660 | 0.945 · 0.995 | 0.970 · 0.999 | 0.945 · 0.978 | 0.980 · 0.998 |
| **six-head CNN, SGD, UPGrad** | 0.894 [0.882, 0.906] | 0.966 [0.960, 0.972] | 0.986 [0.983, 0.988] | 0.570 · 0.649 | 0.975 · 0.994 | 0.995 · 1.000 | 0.965 · 0.989 | 0.965 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.625 [0.612, 0.637] | 0.528 [0.499, 0.558] | 0.705 [0.691, 0.718] | 0.662 · 0.618 | 0.701 · 0.602 | 0.526 · 0.440 | 0.548 · 0.293 | 0.688 · 0.431 |
| **six-head CNN, SGD, MGDA** | 0.626 [0.601, 0.650] | 0.458 [0.433, 0.494] | 0.659 [0.640, 0.677] | 0.527 · 0.402 | 0.701 · 0.623 | 0.547 · 0.411 | 0.528 · 0.312 | 0.691 · 0.431 |
| **six-head CNN, SGD, MGDA-GN** | 0.614 [0.599, 0.630] | 0.453 [0.434, 0.481] | 0.662 [0.648, 0.676] | 0.525 · 0.480 | 0.709 · 0.629 | 0.558 · 0.445 | 0.511 · 0.216 | 0.713 · 0.450 |
| **six-head CNN, SGD, MGDA-LN** | 0.638 [0.620, 0.656] | 0.487 [0.467, 0.513] | 0.689 [0.673, 0.704] | 0.662 · 0.604 | 0.705 · 0.630 | 0.570 · 0.515 | 0.566 · 0.239 | 0.703 · 0.452 |
| **six-head CNN, SGD, MGDA-LGN** | 0.609 [0.589, 0.629] | 0.419 [0.399, 0.451] | 0.633 [0.613, 0.652] | 0.521 · 0.481 | 0.709 · 0.583 | 0.556 · 0.456 | 0.513 · 0.246 | 0.695 · 0.456 |
| **six-head CNN, SGD, SVD-PGA** | 0.616 [0.597, 0.634] | 0.432 [0.409, 0.464] | 0.646 [0.626, 0.666] | 0.504 · 0.486 | 0.709 · 0.630 | 0.611 · 0.446 | 0.508 · 0.211 | 0.686 · 0.469 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.654 [0.634, 0.674] | 0.475 [0.445, 0.516] | 0.678 [0.657, 0.700] | 0.578 · 0.530 | 0.709 · 0.597 | 0.683 · 0.524 | 0.523 · 0.259 | 0.709 · 0.405 |
| **six-head CNN, SGD, UPGrad** | 0.646 [0.629, 0.664] | 0.507 [0.484, 0.538] | 0.702 [0.688, 0.715] | 0.655 · 0.534 | 0.701 · 0.647 | 0.578 · 0.505 | 0.585 · 0.258 | 0.692 · 0.458 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.500 · 0.541 | 0.454 · 0.568 | 0.493 · 0.156 |
| **six-head CNN, SGD, MGDA** | 0.569 · 0.465 | 0.466 · 0.505 | 0.523 · 0.153 |
| **six-head CNN, SGD, MGDA-GN** | 0.511 · 0.473 | 0.458 · 0.473 | 0.493 · 0.151 |
| **six-head CNN, SGD, MGDA-LN** | 0.499 · 0.510 | 0.481 · 0.508 | 0.496 · 0.133 |
| **six-head CNN, SGD, MGDA-LGN** | 0.490 · 0.485 | 0.456 · 0.445 | 0.508 · 0.141 |
| **six-head CNN, SGD, SVD-PGA** | 0.506 · 0.422 | 0.448 · 0.454 | 0.554 · 0.144 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.518 · 0.451 | 0.520 · 0.520 | 0.547 · 0.160 |
| **six-head CNN, SGD, UPGrad** | 0.518 · 0.535 | 0.480 · 0.531 | 0.489 · 0.127 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.699 [0.687, 0.711] | 0.516 [0.488, 0.546] | 0.776 [0.764, 0.787] | 0.753 · 0.617 | 0.784 · 0.594 | 0.576 · 0.434 | 0.627 · 0.276 | 0.757 · 0.421 |
| **six-head CNN, SGD, MGDA** | 0.693 [0.670, 0.715] | 0.443 [0.418, 0.480] | 0.745 [0.730, 0.760] | 0.616 · 0.366 | 0.791 · 0.610 | 0.616 · 0.409 | 0.561 · 0.302 | 0.768 · 0.426 |
| **six-head CNN, SGD, MGDA-GN** | 0.696 [0.681, 0.712] | 0.437 [0.417, 0.465] | 0.743 [0.730, 0.755] | 0.631 · 0.441 | 0.799 · 0.618 | 0.615 · 0.437 | 0.591 · 0.205 | 0.798 · 0.446 |
| **six-head CNN, SGD, MGDA-LN** | 0.712 [0.695, 0.728] | 0.473 [0.454, 0.499] | 0.759 [0.746, 0.772] | 0.749 · 0.585 | 0.783 · 0.616 | 0.605 · 0.504 | 0.651 · 0.227 | 0.780 · 0.448 |
| **six-head CNN, SGD, MGDA-LGN** | 0.682 [0.663, 0.701] | 0.395 [0.374, 0.427] | 0.710 [0.694, 0.726] | 0.584 · 0.433 | 0.788 · 0.569 | 0.616 · 0.448 | 0.597 · 0.233 | 0.778 · 0.452 |
| **six-head CNN, SGD, SVD-PGA** | 0.700 [0.682, 0.718] | 0.414 [0.392, 0.446] | 0.728 [0.713, 0.744] | 0.617 · 0.439 | 0.788 · 0.616 | 0.676 · 0.438 | 0.594 · 0.196 | 0.772 · 0.464 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.733 [0.715, 0.751] | 0.464 [0.434, 0.499] | 0.757 [0.742, 0.773] | 0.699 · 0.520 | 0.769 · 0.585 | 0.746 · 0.515 | 0.600 · 0.246 | 0.788 · 0.401 |
| **six-head CNN, SGD, UPGrad** | 0.694 [0.678, 0.711] | 0.461 [0.438, 0.494] | 0.748 [0.736, 0.760] | 0.743 · 0.516 | 0.791 · 0.641 | 0.630 · 0.496 | 0.659 · 0.257 | 0.639 · 0.324 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.500 · 0.541 | 0.482 · 0.004 | 0.454 · 0.568 | 0.493 · 0.156 |
| **six-head CNN, SGD, MGDA** | 0.569 · 0.465 | 0.484 · 0.004 | 0.466 · 0.505 | 0.523 · 0.153 |
| **six-head CNN, SGD, MGDA-GN** | 0.511 · 0.473 | 0.474 · 0.004 | 0.458 · 0.473 | 0.493 · 0.151 |
| **six-head CNN, SGD, MGDA-LN** | 0.499 · 0.510 | 0.492 · 0.004 | 0.481 · 0.508 | 0.496 · 0.133 |
| **six-head CNN, SGD, MGDA-LGN** | 0.490 · 0.485 | 0.442 · 0.004 | 0.456 · 0.445 | 0.508 · 0.141 |
| **six-head CNN, SGD, SVD-PGA** | 0.506 · 0.422 | 0.466 · 0.004 | 0.448 · 0.454 | 0.554 · 0.144 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.518 · 0.451 | 0.480 · 0.005 | 0.520 · 0.520 | 0.547 · 0.160 |
| **six-head CNN, SGD, UPGrad** | 0.518 · 0.535 | 0.404 · 0.005 | 0.480 · 0.531 | 0.489 · 0.127 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.705 [0.691, 0.718] | 0.844 [0.837, 0.852] | 0.763 [0.754, 0.772] | 0.676 · 0.845 | 0.684 · 0.858 | 0.780 · 0.899 | 0.667 · 0.770 | 0.713 · 0.862 |
| **six-head CNN, SGD, MGDA** | 0.694 [0.682, 0.706] | 0.840 [0.832, 0.850] | 0.761 [0.750, 0.771] | 0.633 · 0.807 | 0.684 · 0.857 | 0.750 · 0.899 | 0.656 · 0.780 | 0.728 · 0.873 |
| **six-head CNN, SGD, MGDA-GN** | 0.701 [0.690, 0.711] | 0.851 [0.843, 0.859] | 0.765 [0.756, 0.774] | 0.684 · 0.832 | 0.684 · 0.866 | 0.772 · 0.913 | 0.654 · 0.790 | 0.718 · 0.877 |
| **six-head CNN, SGD, MGDA-LN** | 0.698 [0.687, 0.708] | 0.852 [0.842, 0.863] | 0.762 [0.750, 0.774] | 0.663 · 0.847 | 0.684 · 0.852 | 0.752 · 0.906 | 0.660 · 0.789 | 0.733 · 0.875 |
| **six-head CNN, SGD, MGDA-LGN** | 0.698 [0.685, 0.710] | 0.844 [0.835, 0.853] | 0.763 [0.752, 0.774] | 0.681 · 0.829 | 0.680 · 0.860 | 0.761 · 0.912 | 0.688 · 0.791 | 0.704 · 0.890 |
| **six-head CNN, SGD, SVD-PGA** | 0.684 [0.669, 0.698] | 0.837 [0.828, 0.846] | 0.748 [0.737, 0.760] | 0.665 · 0.833 | 0.664 · 0.832 | 0.761 · 0.908 | 0.665 · 0.774 | 0.693 · 0.875 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.667 [0.654, 0.680] | 0.837 [0.826, 0.847] | 0.754 [0.743, 0.765] | 0.674 · 0.840 | 0.633 · 0.831 | 0.737 · 0.909 | 0.667 · 0.789 | 0.650 · 0.864 |
| **six-head CNN, SGD, UPGrad** | 0.684 [0.671, 0.698] | 0.851 [0.841, 0.862] | 0.760 [0.750, 0.771] | 0.666 · 0.837 | 0.688 · 0.855 | 0.707 · 0.905 | 0.629 · 0.788 | 0.728 · 0.877 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.517 · 0.562 | 0.549 · 0.937 | 0.517 · 0.415 | 0.516 · 0.681 |
| **six-head CNN, SGD, MGDA** | 0.498 · 0.567 | 0.500 · 0.944 | 0.545 · 0.463 | 0.491 · 0.673 |
| **six-head CNN, SGD, MGDA-GN** | 0.485 · 0.552 | 0.498 · 0.963 | 0.520 · 0.429 | 0.506 · 0.739 |
| **six-head CNN, SGD, MGDA-LN** | 0.493 · 0.532 | 0.494 · 0.968 | 0.530 · 0.452 | 0.496 · 0.698 |
| **six-head CNN, SGD, MGDA-LGN** | 0.480 · 0.566 | 0.494 · 0.949 | 0.525 · 0.446 | 0.525 · 0.720 |
| **six-head CNN, SGD, SVD-PGA** | 0.498 · 0.553 | 0.533 · 0.959 | 0.510 · 0.414 | 0.506 · 0.728 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.461 · 0.540 | 0.543 · 0.950 | 0.507 · 0.424 | 0.482 · 0.705 |
| **six-head CNN, SGD, UPGrad** | 0.481 · 0.539 | 0.498 · 0.972 | 0.522 · 0.401 | 0.471 · 0.669 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.619 [0.602, 0.635] | 0.647 [0.629, 0.670] | 0.655 [0.642, 0.668] | 0.620 · 0.721 | 0.583 · 0.619 | 0.704 · 0.771 | 0.547 · 0.524 | 0.628 · 0.614 |
| **six-head CNN, SGD, MGDA** | 0.600 [0.584, 0.614] | 0.642 [0.625, 0.665] | 0.653 [0.638, 0.668] | 0.567 · 0.698 | 0.578 · 0.625 | 0.659 · 0.769 | 0.541 · 0.571 | 0.626 · 0.600 |
| **six-head CNN, SGD, MGDA-GN** | 0.604 [0.591, 0.616] | 0.673 [0.655, 0.692] | 0.665 [0.653, 0.678] | 0.602 · 0.754 | 0.578 · 0.662 | 0.691 · 0.788 | 0.533 · 0.556 | 0.624 · 0.602 |
| **six-head CNN, SGD, MGDA-LN** | 0.605 [0.592, 0.619] | 0.653 [0.631, 0.680] | 0.657 [0.640, 0.674] | 0.594 · 0.709 | 0.578 · 0.642 | 0.674 · 0.775 | 0.548 · 0.552 | 0.633 · 0.580 |
| **six-head CNN, SGD, MGDA-LGN** | 0.610 [0.595, 0.624] | 0.665 [0.644, 0.689] | 0.665 [0.651, 0.680] | 0.608 · 0.736 | 0.578 · 0.650 | 0.678 · 0.785 | 0.574 · 0.581 | 0.647 · 0.675 |
| **six-head CNN, SGD, SVD-PGA** | 0.605 [0.588, 0.622] | 0.665 [0.645, 0.686] | 0.658 [0.643, 0.672] | 0.598 · 0.756 | 0.598 · 0.675 | 0.678 · 0.794 | 0.548 · 0.541 | 0.646 · 0.655 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.585 [0.570, 0.600] | 0.653 [0.634, 0.677] | 0.653 [0.639, 0.667] | 0.602 · 0.738 | 0.589 · 0.604 | 0.635 · 0.785 | 0.555 · 0.561 | 0.578 · 0.675 |
| **six-head CNN, SGD, UPGrad** | 0.581 [0.564, 0.599] | 0.637 [0.620, 0.658] | 0.645 [0.629, 0.661] | 0.589 · 0.708 | 0.584 · 0.599 | 0.615 · 0.743 | 0.486 · 0.525 | 0.626 · 0.610 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.517 · 0.562 | 0.517 · 0.415 | 0.516 · 0.681 |
| **six-head CNN, SGD, MGDA** | 0.498 · 0.567 | 0.545 · 0.463 | 0.491 · 0.673 |
| **six-head CNN, SGD, MGDA-GN** | 0.485 · 0.552 | 0.520 · 0.429 | 0.506 · 0.739 |
| **six-head CNN, SGD, MGDA-LN** | 0.493 · 0.532 | 0.530 · 0.452 | 0.496 · 0.698 |
| **six-head CNN, SGD, MGDA-LGN** | 0.480 · 0.566 | 0.525 · 0.446 | 0.525 · 0.720 |
| **six-head CNN, SGD, SVD-PGA** | 0.498 · 0.553 | 0.510 · 0.414 | 0.506 · 0.728 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.461 · 0.540 | 0.507 · 0.424 | 0.482 · 0.705 |
| **six-head CNN, SGD, UPGrad** | 0.481 · 0.539 | 0.522 · 0.401 | 0.471 · 0.669 |
