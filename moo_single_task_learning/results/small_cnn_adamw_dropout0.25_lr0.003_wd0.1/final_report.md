# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5
- six-head CNN, AdamW, MGDA: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
- six-head CNN, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.859 [0.846, 0.871] | 0.938 [0.930, 0.947] | 0.976 [0.972, 0.979] | 0.565 · 0.693 | 0.970 · 0.991 | 0.990 · 1.000 | 0.790 · 0.941 | 0.980 · 1.000 |
| **six-head CNN, AdamW, MGDA** | 0.834 [0.818, 0.850] | 0.868 [0.850, 0.887] | 0.950 [0.943, 0.956] | 0.690 · 0.667 | 0.880 · 0.934 | 0.945 · 0.983 | 0.780 · 0.949 | 0.875 · 0.944 |
| **six-head CNN, AdamW, MGDA-GN** | 0.844 [0.829, 0.858] | 0.866 [0.849, 0.884] | 0.940 [0.932, 0.947] | 0.725 · 0.694 | 0.935 · 0.990 | 0.995 · 0.999 | 0.915 · 0.966 | 0.650 · 0.845 |
| **six-head CNN, AdamW, MGDA-LN** | 0.819 [0.805, 0.834] | 0.916 [0.905, 0.929] | 0.962 [0.956, 0.967] | 0.345 · 0.577 | 0.900 · 0.940 | 0.990 · 0.999 | 0.970 · 0.997 | 0.890 · 0.978 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.829 [0.813, 0.845] | 0.863 [0.845, 0.881] | 0.926 [0.918, 0.933] | 0.540 · 0.598 | 0.880 · 0.932 | 0.965 · 0.992 | 0.885 · 0.952 | 0.875 · 0.933 |
| **six-head CNN, AdamW, SVD-PGA** | 0.712 [0.695, 0.729] | 0.795 [0.778, 0.812] | 0.883 [0.873, 0.893] | 0.415 · 0.368 | 0.835 · 0.940 | 0.945 · 0.975 | 0.705 · 0.855 | 0.660 · 0.829 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.804 [0.787, 0.820] | 0.896 [0.883, 0.908] | 0.945 [0.937, 0.952] | 0.540 · 0.639 | 0.915 · 0.980 | 0.965 · 0.991 | 0.920 · 0.982 | 0.680 · 0.839 |
| **six-head CNN, AdamW, UPGrad** | 0.847 [0.831, 0.863] | 0.871 [0.856, 0.888] | 0.943 [0.935, 0.950] | 0.490 · 0.622 | 0.945 · 0.986 | 0.965 · 0.999 | 0.925 · 0.990 | 0.910 · 0.950 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.634 [0.614, 0.654] | 0.506 [0.485, 0.532] | 0.680 [0.666, 0.693] | 0.636 · 0.563 | 0.660 · 0.624 | 0.580 · 0.593 | 0.508 · 0.252 | 0.687 · 0.435 |
| **six-head CNN, AdamW, MGDA** | 0.631 [0.617, 0.644] | 0.488 [0.469, 0.509] | 0.647 [0.634, 0.658] | 0.618 · 0.570 | 0.682 · 0.645 | 0.500 · 0.338 | 0.546 · 0.258 | 0.708 · 0.456 |
| **six-head CNN, AdamW, MGDA-GN** | 0.579 [0.564, 0.594] | 0.425 [0.402, 0.454] | 0.596 [0.578, 0.614] | 0.562 · 0.575 | 0.725 · 0.615 | 0.500 · 0.518 | 0.542 · 0.221 | 0.591 · 0.416 |
| **six-head CNN, AdamW, MGDA-LN** | 0.593 [0.582, 0.604] | 0.456 [0.437, 0.482] | 0.635 [0.620, 0.649] | 0.661 · 0.518 | 0.699 · 0.634 | 0.500 · 0.553 | 0.528 · 0.218 | 0.611 · 0.371 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.603 [0.582, 0.626] | 0.424 [0.408, 0.448] | 0.640 [0.625, 0.656] | 0.620 · 0.478 | 0.672 · 0.572 | 0.468 · 0.442 | 0.542 · 0.228 | 0.675 · 0.442 |
| **six-head CNN, AdamW, SVD-PGA** | 0.623 [0.601, 0.645] | 0.457 [0.436, 0.486] | 0.653 [0.633, 0.672] | 0.634 · 0.528 | 0.668 · 0.621 | 0.586 · 0.494 | 0.556 · 0.286 | 0.674 · 0.413 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.620 [0.604, 0.634] | 0.450 [0.430, 0.476] | 0.625 [0.608, 0.642] | 0.684 · 0.575 | 0.593 · 0.522 | 0.500 · 0.326 | 0.528 · 0.220 | 0.707 · 0.401 |
| **six-head CNN, AdamW, UPGrad** | 0.626 [0.613, 0.639] | 0.485 [0.462, 0.512] | 0.674 [0.662, 0.687] | 0.589 · 0.566 | 0.707 · 0.633 | 0.544 · 0.417 | 0.565 · 0.232 | 0.697 · 0.440 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.575 · 0.527 | 0.457 · 0.559 | 0.498 · 0.124 |
| **six-head CNN, AdamW, MGDA** | 0.588 · 0.532 | 0.474 · 0.539 | 0.520 · 0.099 |
| **six-head CNN, AdamW, MGDA-GN** | 0.510 · 0.408 | 0.442 · 0.521 | 0.504 · 0.093 |
| **six-head CNN, AdamW, MGDA-LN** | 0.515 · 0.442 | 0.427 · 0.523 | 0.474 · 0.109 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.472 · 0.371 | 0.497 · 0.486 | 0.530 · 0.128 |
| **six-head CNN, AdamW, SVD-PGA** | 0.477 · 0.508 | 0.493 · 0.471 | 0.505 · 0.130 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.517 · 0.425 | 0.538 · 0.537 | 0.528 · 0.125 |
| **six-head CNN, AdamW, UPGrad** | 0.502 · 0.454 | 0.486 · 0.530 | 0.506 · 0.138 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.701 [0.683, 0.718] | 0.491 [0.469, 0.516] | 0.753 [0.741, 0.765] | 0.744 · 0.556 | 0.750 · 0.616 | 0.596 · 0.588 | 0.563 · 0.243 | 0.765 · 0.425 |
| **six-head CNN, AdamW, MGDA** | 0.680 [0.667, 0.692] | 0.455 [0.434, 0.484] | 0.715 [0.704, 0.725] | 0.680 · 0.531 | 0.763 · 0.630 | 0.500 · 0.312 | 0.579 · 0.248 | 0.795 · 0.453 |
| **six-head CNN, AdamW, MGDA-GN** | 0.658 [0.644, 0.671] | 0.405 [0.383, 0.434] | 0.678 [0.662, 0.693] | 0.671 · 0.568 | 0.811 · 0.606 | 0.500 · 0.509 | 0.633 · 0.206 | 0.692 · 0.413 |
| **six-head CNN, AdamW, MGDA-LN** | 0.658 [0.648, 0.669] | 0.425 [0.404, 0.450] | 0.696 [0.683, 0.708] | 0.728 · 0.484 | 0.748 · 0.605 | 0.500 · 0.548 | 0.618 · 0.203 | 0.719 · 0.369 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.660 [0.640, 0.681] | 0.389 [0.372, 0.414] | 0.702 [0.687, 0.716] | 0.662 · 0.425 | 0.746 · 0.564 | 0.503 · 0.435 | 0.608 · 0.214 | 0.747 · 0.424 |
| **six-head CNN, AdamW, SVD-PGA** | 0.695 [0.676, 0.715] | 0.434 [0.410, 0.464] | 0.723 [0.705, 0.740] | 0.740 · 0.512 | 0.741 · 0.597 | 0.615 · 0.476 | 0.639 · 0.279 | 0.744 · 0.397 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.686 [0.672, 0.698] | 0.427 [0.407, 0.452] | 0.689 [0.674, 0.704] | 0.776 · 0.566 | 0.725 · 0.516 | 0.500 · 0.279 | 0.577 · 0.208 | 0.783 · 0.401 |
| **six-head CNN, AdamW, UPGrad** | 0.699 [0.686, 0.711] | 0.469 [0.447, 0.496] | 0.749 [0.737, 0.761] | 0.658 · 0.556 | 0.795 · 0.631 | 0.594 · 0.409 | 0.645 · 0.220 | 0.780 · 0.436 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.575 · 0.527 | 0.488 · 0.004 | 0.457 · 0.559 | 0.498 · 0.124 |
| **six-head CNN, AdamW, MGDA** | 0.588 · 0.532 | 0.462 · 0.005 | 0.474 · 0.539 | 0.520 · 0.099 |
| **six-head CNN, AdamW, MGDA-GN** | 0.510 · 0.408 | 0.470 · 0.004 | 0.442 · 0.521 | 0.504 · 0.093 |
| **six-head CNN, AdamW, MGDA-LN** | 0.515 · 0.442 | 0.448 · 0.004 | 0.427 · 0.523 | 0.474 · 0.109 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.472 · 0.371 | 0.448 · 0.005 | 0.497 · 0.486 | 0.530 · 0.128 |
| **six-head CNN, AdamW, SVD-PGA** | 0.477 · 0.508 | 0.478 · 0.005 | 0.493 · 0.471 | 0.505 · 0.130 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.517 · 0.425 | 0.500 · 0.006 | 0.538 · 0.537 | 0.528 · 0.125 |
| **six-head CNN, AdamW, UPGrad** | 0.502 · 0.454 | 0.460 · 0.004 | 0.486 · 0.530 | 0.506 · 0.138 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.696 [0.682, 0.710] | 0.841 [0.834, 0.850] | 0.751 [0.740, 0.763] | 0.673 · 0.847 | 0.689 · 0.863 | 0.733 · 0.897 | 0.675 · 0.780 | 0.719 · 0.875 |
| **six-head CNN, AdamW, MGDA** | 0.691 [0.675, 0.707] | 0.833 [0.822, 0.845] | 0.754 [0.741, 0.766] | 0.586 · 0.786 | 0.674 · 0.857 | 0.789 · 0.923 | 0.654 · 0.764 | 0.719 · 0.847 |
| **six-head CNN, AdamW, MGDA-GN** | 0.680 [0.668, 0.692] | 0.819 [0.809, 0.829] | 0.727 [0.716, 0.738] | 0.600 · 0.779 | 0.665 · 0.841 | 0.783 · 0.911 | 0.656 · 0.781 | 0.690 · 0.870 |
| **six-head CNN, AdamW, MGDA-LN** | 0.671 [0.657, 0.685] | 0.832 [0.824, 0.843] | 0.746 [0.736, 0.756] | 0.653 · 0.824 | 0.678 · 0.868 | 0.710 · 0.910 | 0.658 · 0.775 | 0.692 · 0.863 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.677 [0.662, 0.691] | 0.837 [0.829, 0.846] | 0.734 [0.722, 0.747] | 0.639 · 0.841 | 0.638 · 0.866 | 0.768 · 0.911 | 0.679 · 0.781 | 0.694 · 0.848 |
| **six-head CNN, AdamW, SVD-PGA** | 0.654 [0.636, 0.672] | 0.815 [0.805, 0.826] | 0.719 [0.706, 0.732] | 0.584 · 0.811 | 0.704 · 0.858 | 0.657 · 0.854 | 0.656 · 0.791 | 0.664 · 0.745 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.693 [0.675, 0.710] | 0.841 [0.831, 0.853] | 0.752 [0.736, 0.767] | 0.631 · 0.866 | 0.694 · 0.864 | 0.754 · 0.906 | 0.629 · 0.759 | 0.713 · 0.856 |
| **six-head CNN, AdamW, UPGrad** | 0.693 [0.677, 0.708] | 0.849 [0.839, 0.859] | 0.753 [0.741, 0.765] | 0.660 · 0.878 | 0.685 · 0.869 | 0.762 · 0.906 | 0.673 · 0.783 | 0.706 · 0.875 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.485 · 0.545 | 0.500 · 0.942 | 0.522 · 0.362 | 0.506 · 0.661 |
| **six-head CNN, AdamW, MGDA** | 0.533 · 0.552 | 0.488 · 0.942 | 0.534 · 0.496 | 0.513 · 0.681 |
| **six-head CNN, AdamW, MGDA-GN** | 0.490 · 0.544 | 0.494 · 0.945 | 0.511 · 0.362 | 0.512 · 0.668 |
| **six-head CNN, AdamW, MGDA-LN** | 0.468 · 0.557 | 0.494 · 0.946 | 0.511 · 0.379 | 0.460 · 0.652 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.492 · 0.518 | 0.494 · 0.956 | 0.521 · 0.375 | 0.496 · 0.677 |
| **six-head CNN, AdamW, SVD-PGA** | 0.546 · 0.581 | 0.567 · 0.958 | 0.534 · 0.478 | 0.464 · 0.663 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.489 · 0.526 | 0.483 · 0.949 | 0.566 · 0.440 | 0.554 · 0.704 |
| **six-head CNN, AdamW, UPGrad** | 0.478 · 0.534 | 0.483 · 0.974 | 0.519 · 0.416 | 0.542 · 0.713 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.594 [0.576, 0.611] | 0.626 [0.607, 0.651] | 0.631 [0.613, 0.648] | 0.594 · 0.707 | 0.569 · 0.596 | 0.624 · 0.720 | 0.561 · 0.552 | 0.634 · 0.609 |
| **six-head CNN, AdamW, MGDA** | 0.612 [0.593, 0.631] | 0.643 [0.622, 0.671] | 0.654 [0.638, 0.669] | 0.532 · 0.661 | 0.596 · 0.649 | 0.726 · 0.808 | 0.509 · 0.541 | 0.657 · 0.628 |
| **six-head CNN, AdamW, MGDA-GN** | 0.610 [0.595, 0.626] | 0.622 [0.602, 0.647] | 0.627 [0.613, 0.642] | 0.566 · 0.705 | 0.572 · 0.669 | 0.700 · 0.767 | 0.556 · 0.560 | 0.649 · 0.596 |
| **six-head CNN, AdamW, MGDA-LN** | 0.571 [0.553, 0.588] | 0.621 [0.604, 0.641] | 0.634 [0.620, 0.648] | 0.566 · 0.713 | 0.587 · 0.619 | 0.572 · 0.781 | 0.549 · 0.542 | 0.635 · 0.575 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.579 [0.561, 0.596] | 0.615 [0.592, 0.644] | 0.610 [0.591, 0.629] | 0.516 · 0.689 | 0.596 · 0.653 | 0.680 · 0.759 | 0.559 · 0.569 | 0.600 · 0.617 |
| **six-head CNN, AdamW, SVD-PGA** | 0.585 [0.565, 0.606] | 0.625 [0.606, 0.649] | 0.633 [0.617, 0.649] | 0.579 · 0.699 | 0.635 · 0.603 | 0.507 · 0.614 | 0.552 · 0.581 | 0.642 · 0.616 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.614 [0.593, 0.635] | 0.638 [0.613, 0.667] | 0.646 [0.626, 0.666] | 0.600 · 0.719 | 0.592 · 0.656 | 0.690 · 0.804 | 0.505 · 0.523 | 0.617 · 0.564 |
| **six-head CNN, AdamW, UPGrad** | 0.598 [0.579, 0.617] | 0.648 [0.622, 0.676] | 0.647 [0.631, 0.664] | 0.564 · 0.732 | 0.583 · 0.675 | 0.663 · 0.784 | 0.586 · 0.556 | 0.634 · 0.609 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.485 · 0.545 | 0.522 · 0.362 | 0.506 · 0.661 |
| **six-head CNN, AdamW, MGDA** | 0.533 · 0.552 | 0.534 · 0.496 | 0.513 · 0.681 |
| **six-head CNN, AdamW, MGDA-GN** | 0.490 · 0.544 | 0.511 · 0.362 | 0.512 · 0.668 |
| **six-head CNN, AdamW, MGDA-LN** | 0.468 · 0.557 | 0.511 · 0.379 | 0.460 · 0.652 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.492 · 0.518 | 0.521 · 0.375 | 0.496 · 0.677 |
| **six-head CNN, AdamW, SVD-PGA** | 0.546 · 0.581 | 0.534 · 0.478 | 0.464 · 0.663 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.489 · 0.526 | 0.566 · 0.440 | 0.554 · 0.704 |
| **six-head CNN, AdamW, UPGrad** | 0.478 · 0.534 | 0.519 · 0.416 | 0.542 · 0.713 |
