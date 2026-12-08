# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.03`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.843 [0.826, 0.860] | 0.881 [0.863, 0.901] | 0.941 [0.933, 0.949] | 0.540 · 0.614 | 0.920 · 0.961 | 0.965 · 0.988 | 0.890 · 0.894 | 0.900 · 0.976 |
| **six-head CNN, SGD, MGDA** | 0.867 [0.852, 0.882] | 0.913 [0.900, 0.926] | 0.956 [0.948, 0.962] | 0.600 · 0.616 | 0.940 · 0.968 | 0.980 · 0.998 | 0.945 · 0.972 | 0.870 · 0.951 |
| **six-head CNN, SGD, MGDA-GN** | 0.824 [0.809, 0.839] | 0.912 [0.900, 0.924] | 0.955 [0.947, 0.962] | 0.605 · 0.708 | 0.890 · 0.970 | 0.990 · 0.997 | 0.745 · 0.883 | 0.890 · 0.991 |
| **six-head CNN, SGD, MGDA-LN** | 0.844 [0.829, 0.858] | 0.914 [0.903, 0.924] | 0.955 [0.949, 0.961] | 0.540 · 0.607 | 0.950 · 0.993 | 0.990 · 0.999 | 0.855 · 0.969 | 0.885 · 0.994 |
| **six-head CNN, SGD, MGDA-LGN** | 0.773 [0.756, 0.790] | 0.869 [0.854, 0.884] | 0.941 [0.934, 0.948] | 0.560 · 0.735 | 0.905 · 0.966 | 0.985 · 0.997 | 0.710 · 0.862 | 0.705 · 0.798 |
| **six-head CNN, SGD, SVD-PGA** | 0.775 [0.759, 0.790] | 0.895 [0.883, 0.907] | 0.949 [0.942, 0.956] | 0.480 · 0.585 | 0.945 · 0.987 | 0.985 · 0.999 | 0.565 · 0.945 | 0.900 · 0.997 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.863 [0.853, 0.873] | 0.935 [0.925, 0.945] | 0.968 [0.962, 0.973] | 0.605 · 0.671 | 0.980 · 0.989 | 0.995 · 1.000 | 0.755 · 0.916 | 0.980 · 0.997 |
| **six-head CNN, SGD, UPGrad** | 0.892 [0.878, 0.905] | 0.928 [0.914, 0.943] | 0.966 [0.961, 0.971] | 0.680 · 0.741 | 0.930 · 0.982 | 0.995 · 1.000 | 0.930 · 0.962 | 0.925 · 0.968 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.589 [0.573, 0.607] | 0.398 [0.392, 0.409] | 0.621 [0.608, 0.633] | 0.600 · 0.552 | 0.662 · 0.534 | 0.500 · 0.550 | 0.513 · 0.191 | 0.596 · 0.362 |
| **six-head CNN, SGD, MGDA** | 0.578 [0.561, 0.593] | 0.469 [0.442, 0.503] | 0.657 [0.641, 0.671] | 0.495 · 0.444 | 0.624 · 0.645 | 0.663 · 0.600 | 0.561 · 0.298 | 0.676 · 0.373 |
| **six-head CNN, SGD, MGDA-GN** | 0.621 [0.607, 0.635] | 0.478 [0.455, 0.506] | 0.665 [0.648, 0.681] | 0.608 · 0.562 | 0.688 · 0.565 | 0.526 · 0.450 | 0.547 · 0.191 | 0.713 · 0.378 |
| **six-head CNN, SGD, MGDA-LN** | 0.627 [0.615, 0.639] | 0.479 [0.459, 0.506] | 0.665 [0.651, 0.679] | 0.636 · 0.485 | 0.701 · 0.617 | 0.500 · 0.482 | 0.515 · 0.251 | 0.691 · 0.408 |
| **six-head CNN, SGD, MGDA-LGN** | 0.628 [0.613, 0.641] | 0.511 [0.490, 0.537] | 0.700 [0.685, 0.716] | 0.685 · 0.589 | 0.632 · 0.633 | 0.526 · 0.438 | 0.554 · 0.297 | 0.685 · 0.430 |
| **six-head CNN, SGD, SVD-PGA** | 0.676 [0.659, 0.692] | 0.503 [0.481, 0.531] | 0.695 [0.682, 0.707] | 0.644 · 0.584 | 0.701 · 0.608 | 0.672 · 0.534 | 0.515 · 0.240 | 0.701 · 0.414 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.616 [0.607, 0.627] | 0.454 [0.440, 0.474] | 0.654 [0.643, 0.665] | 0.606 · 0.527 | 0.701 · 0.662 | 0.526 · 0.449 | 0.532 · 0.251 | 0.704 · 0.442 |
| **six-head CNN, SGD, UPGrad** | 0.611 [0.598, 0.623] | 0.484 [0.462, 0.513] | 0.680 [0.664, 0.695] | 0.641 · 0.546 | 0.703 · 0.618 | 0.500 · 0.494 | 0.516 · 0.324 | 0.696 · 0.448 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.485 · 0.377 | 0.495 · 0.492 | 0.477 · 0.094 |
| **six-head CNN, SGD, MGDA** | 0.411 · 0.374 | 0.498 · 0.551 | 0.484 · 0.125 |
| **six-head CNN, SGD, MGDA-GN** | 0.518 · 0.445 | 0.442 · 0.533 | 0.520 · 0.113 |
| **six-head CNN, SGD, MGDA-LN** | 0.512 · 0.505 | 0.538 · 0.520 | 0.514 · 0.110 |
| **six-head CNN, SGD, MGDA-LGN** | 0.556 · 0.469 | 0.481 · 0.564 | 0.500 · 0.173 |
| **six-head CNN, SGD, SVD-PGA** | 0.610 · 0.557 | 0.471 · 0.515 | 0.533 · 0.137 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.499 · 0.402 | 0.443 · 0.493 | 0.515 · 0.127 |
| **six-head CNN, SGD, UPGrad** | 0.516 · 0.486 | 0.427 · 0.510 | 0.594 · 0.199 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.625 [0.608, 0.641] | 0.335 [0.326, 0.347] | 0.674 [0.661, 0.687] | 0.700 · 0.538 | 0.623 · 0.313 | 0.500 · 0.546 | 0.572 · 0.191 | 0.658 · 0.356 |
| **six-head CNN, SGD, MGDA** | 0.630 [0.613, 0.645] | 0.445 [0.416, 0.481] | 0.731 [0.717, 0.745] | 0.559 · 0.426 | 0.602 · 0.567 | 0.689 · 0.591 | 0.642 · 0.284 | 0.762 · 0.368 |
| **six-head CNN, SGD, MGDA-GN** | 0.704 [0.692, 0.717] | 0.469 [0.446, 0.497] | 0.759 [0.746, 0.771] | 0.726 · 0.554 | 0.779 · 0.562 | 0.576 · 0.448 | 0.627 · 0.176 | 0.798 · 0.374 |
| **six-head CNN, SGD, MGDA-LN** | 0.673 [0.660, 0.684] | 0.451 [0.432, 0.478] | 0.731 [0.718, 0.744] | 0.675 · 0.427 | 0.776 · 0.608 | 0.500 · 0.460 | 0.562 · 0.246 | 0.768 · 0.406 |
| **six-head CNN, SGD, MGDA-LGN** | 0.658 [0.643, 0.671] | 0.456 [0.432, 0.487] | 0.745 [0.729, 0.761] | 0.691 · 0.447 | 0.621 · 0.568 | 0.576 · 0.434 | 0.585 · 0.295 | 0.757 · 0.425 |
| **six-head CNN, SGD, SVD-PGA** | 0.750 [0.734, 0.766] | 0.493 [0.471, 0.520] | 0.773 [0.763, 0.782] | 0.756 · 0.583 | 0.791 · 0.594 | 0.739 · 0.525 | 0.562 · 0.232 | 0.775 · 0.408 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.695 [0.685, 0.705] | 0.439 [0.423, 0.459] | 0.741 [0.730, 0.750] | 0.705 · 0.503 | 0.769 · 0.637 | 0.576 · 0.445 | 0.621 · 0.241 | 0.791 · 0.437 |
| **six-head CNN, SGD, UPGrad** | 0.687 [0.675, 0.698] | 0.478 [0.458, 0.508] | 0.773 [0.761, 0.784] | 0.762 · 0.545 | 0.795 · 0.617 | 0.500 · 0.491 | 0.610 · 0.318 | 0.772 · 0.447 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.485 · 0.377 | 0.410 · 0.005 | 0.495 · 0.492 | 0.477 · 0.094 |
| **six-head CNN, SGD, MGDA** | 0.411 · 0.374 | 0.460 · 0.011 | 0.498 · 0.551 | 0.484 · 0.125 |
| **six-head CNN, SGD, MGDA-GN** | 0.518 · 0.445 | 0.496 · 0.004 | 0.442 · 0.533 | 0.520 · 0.113 |
| **six-head CNN, SGD, MGDA-LN** | 0.512 · 0.505 | 0.450 · 0.005 | 0.538 · 0.520 | 0.514 · 0.110 |
| **six-head CNN, SGD, MGDA-LGN** | 0.556 · 0.469 | 0.426 · 0.005 | 0.481 · 0.564 | 0.500 · 0.173 |
| **six-head CNN, SGD, SVD-PGA** | 0.610 · 0.557 | 0.498 · 0.006 | 0.471 · 0.515 | 0.533 · 0.137 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.499 · 0.402 | 0.470 · 0.004 | 0.443 · 0.493 | 0.515 · 0.127 |
| **six-head CNN, SGD, UPGrad** | 0.516 · 0.486 | 0.496 · 0.008 | 0.427 · 0.510 | 0.594 · 0.199 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.679 [0.667, 0.693] | 0.837 [0.828, 0.846] | 0.738 [0.727, 0.748] | 0.590 · 0.831 | 0.703 · 0.867 | 0.722 · 0.912 | 0.679 · 0.790 | 0.692 · 0.852 |
| **six-head CNN, SGD, MGDA** | 0.660 [0.645, 0.677] | 0.823 [0.814, 0.834] | 0.729 [0.718, 0.741] | 0.625 · 0.802 | 0.633 · 0.842 | 0.688 · 0.902 | 0.667 · 0.790 | 0.676 · 0.853 |
| **six-head CNN, SGD, MGDA-GN** | 0.663 [0.649, 0.677] | 0.832 [0.822, 0.843] | 0.733 [0.721, 0.745] | 0.622 · 0.827 | 0.687 · 0.861 | 0.677 · 0.886 | 0.654 · 0.787 | 0.687 · 0.869 |
| **six-head CNN, SGD, MGDA-LN** | 0.684 [0.672, 0.697] | 0.842 [0.832, 0.853] | 0.741 [0.728, 0.753] | 0.617 · 0.824 | 0.676 · 0.831 | 0.697 · 0.880 | 0.671 · 0.782 | 0.723 · 0.883 |
| **six-head CNN, SGD, MGDA-LGN** | 0.650 [0.636, 0.664] | 0.824 [0.817, 0.831] | 0.718 [0.707, 0.728] | 0.626 · 0.888 | 0.677 · 0.859 | 0.674 · 0.880 | 0.658 · 0.783 | 0.684 · 0.873 |
| **six-head CNN, SGD, SVD-PGA** | 0.682 [0.665, 0.699] | 0.844 [0.835, 0.853] | 0.743 [0.730, 0.755] | 0.664 · 0.856 | 0.673 · 0.826 | 0.730 · 0.904 | 0.658 · 0.779 | 0.700 · 0.883 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.701 [0.692, 0.710] | 0.848 [0.841, 0.854] | 0.752 [0.743, 0.761] | 0.656 · 0.865 | 0.680 · 0.858 | 0.777 · 0.912 | 0.658 · 0.793 | 0.740 · 0.862 |
| **six-head CNN, SGD, UPGrad** | 0.688 [0.677, 0.700] | 0.842 [0.835, 0.849] | 0.745 [0.734, 0.755] | 0.642 · 0.859 | 0.688 · 0.867 | 0.759 · 0.909 | 0.667 · 0.785 | 0.702 · 0.868 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.496 · 0.509 | 0.543 · 0.969 | 0.511 · 0.352 | 0.519 · 0.665 |
| **six-head CNN, SGD, MGDA** | 0.469 · 0.546 | 0.547 · 0.965 | 0.525 · 0.411 | 0.467 · 0.670 |
| **six-head CNN, SGD, MGDA-GN** | 0.492 · 0.545 | 0.549 · 0.963 | 0.510 · 0.370 | 0.432 · 0.684 |
| **six-head CNN, SGD, MGDA-LN** | 0.525 · 0.551 | 0.547 · 0.973 | 0.520 · 0.401 | 0.469 · 0.667 |
| **six-head CNN, SGD, MGDA-LGN** | 0.501 · 0.520 | 0.584 · 0.961 | 0.499 · 0.370 | 0.442 · 0.688 |
| **six-head CNN, SGD, SVD-PGA** | 0.472 · 0.510 | 0.535 · 0.964 | 0.539 · 0.383 | 0.534 · 0.710 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.496 · 0.585 | 0.483 · 0.960 | 0.520 · 0.356 | 0.542 · 0.701 |
| **six-head CNN, SGD, UPGrad** | 0.475 · 0.516 | 0.494 · 0.952 | 0.525 · 0.396 | 0.521 · 0.673 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.591 [0.574, 0.610] | 0.613 [0.594, 0.637] | 0.622 [0.608, 0.636] | 0.548 · 0.707 | 0.614 · 0.625 | 0.590 · 0.766 | 0.537 · 0.549 | 0.657 · 0.600 |
| **six-head CNN, SGD, MGDA** | 0.564 [0.546, 0.582] | 0.612 [0.595, 0.635] | 0.617 [0.602, 0.632] | 0.556 · 0.692 | 0.596 · 0.588 | 0.544 · 0.727 | 0.524 · 0.563 | 0.582 · 0.587 |
| **six-head CNN, SGD, MGDA-GN** | 0.553 [0.536, 0.569] | 0.623 [0.606, 0.646] | 0.612 [0.595, 0.630] | 0.543 · 0.690 | 0.578 · 0.679 | 0.506 · 0.700 | 0.549 · 0.529 | 0.606 · 0.567 |
| **six-head CNN, SGD, MGDA-LN** | 0.586 [0.571, 0.601] | 0.625 [0.605, 0.650] | 0.621 [0.603, 0.638] | 0.587 · 0.717 | 0.571 · 0.610 | 0.537 · 0.693 | 0.539 · 0.537 | 0.642 · 0.648 |
| **six-head CNN, SGD, MGDA-LGN** | 0.533 [0.517, 0.548] | 0.607 [0.592, 0.624] | 0.596 [0.581, 0.610] | 0.516 · 0.762 | 0.616 · 0.634 | 0.505 · 0.678 | 0.488 · 0.542 | 0.643 · 0.639 |
| **six-head CNN, SGD, SVD-PGA** | 0.590 [0.569, 0.611] | 0.642 [0.620, 0.666] | 0.628 [0.610, 0.647] | 0.564 · 0.711 | 0.601 · 0.625 | 0.672 · 0.758 | 0.509 · 0.528 | 0.628 · 0.638 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.593 [0.582, 0.603] | 0.654 [0.640, 0.671] | 0.646 [0.634, 0.658] | 0.555 · 0.751 | 0.578 · 0.607 | 0.703 · 0.776 | 0.500 · 0.513 | 0.638 · 0.553 |
| **six-head CNN, SGD, UPGrad** | 0.581 [0.565, 0.596] | 0.622 [0.606, 0.644] | 0.622 [0.606, 0.638] | 0.540 · 0.693 | 0.584 · 0.630 | 0.657 · 0.749 | 0.507 · 0.559 | 0.649 · 0.578 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.496 · 0.509 | 0.511 · 0.352 | 0.519 · 0.665 |
| **six-head CNN, SGD, MGDA** | 0.469 · 0.546 | 0.525 · 0.411 | 0.467 · 0.670 |
| **six-head CNN, SGD, MGDA-GN** | 0.492 · 0.545 | 0.510 · 0.370 | 0.432 · 0.684 |
| **six-head CNN, SGD, MGDA-LN** | 0.525 · 0.551 | 0.520 · 0.401 | 0.469 · 0.667 |
| **six-head CNN, SGD, MGDA-LGN** | 0.501 · 0.520 | 0.499 · 0.370 | 0.442 · 0.688 |
| **six-head CNN, SGD, SVD-PGA** | 0.472 · 0.510 | 0.539 · 0.383 | 0.534 · 0.710 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.496 · 0.585 | 0.520 · 0.356 | 0.542 · 0.701 |
| **six-head CNN, SGD, UPGrad** | 0.475 · 0.516 | 0.525 · 0.396 | 0.521 · 0.673 |
