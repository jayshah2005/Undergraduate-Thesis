# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.0001`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4
- six-head CNN, AdamW, UPGrad: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.899 [0.886, 0.911] | 0.970 [0.962, 0.977] | 0.988 [0.984, 0.990] | 0.630 · 0.760 | 0.940 · 0.947 | 0.995 · 1.000 | 0.965 · 0.998 | 0.965 · 0.999 |
| **six-head CNN, AdamW, MGDA** | 0.859 [0.847, 0.870] | 0.946 [0.938, 0.954] | 0.976 [0.972, 0.979] | 0.490 · 0.632 | 0.965 · 0.985 | 0.975 · 0.996 | 0.900 · 0.945 | 0.965 · 0.998 |
| **six-head CNN, AdamW, MGDA-GN** | 0.879 [0.862, 0.896] | 0.938 [0.925, 0.951] | 0.972 [0.966, 0.978] | 0.690 · 0.679 | 0.950 · 0.994 | 0.949 · 0.988 | 0.980 · 0.984 | 0.825 · 0.921 |
| **six-head CNN, AdamW, MGDA-LN** | 0.835 [0.819, 0.851] | 0.924 [0.912, 0.937] | 0.964 [0.958, 0.970] | 0.550 · 0.677 | 0.970 · 0.995 | 0.980 · 0.998 | 0.830 · 0.966 | 0.845 · 0.934 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.876 [0.861, 0.891] | 0.933 [0.922, 0.943] | 0.970 [0.964, 0.974] | 0.660 · 0.621 | 0.895 · 0.976 | 0.945 · 0.992 | 0.965 · 0.985 | 0.915 · 0.992 |
| **six-head CNN, AdamW, SVD-PGA** | 0.788 [0.775, 0.802] | 0.858 [0.846, 0.870] | 0.930 [0.922, 0.937] | 0.510 · 0.483 | 0.965 · 0.998 | 0.975 · 0.997 | 0.625 · 0.812 | 0.865 · 0.981 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.789 [0.776, 0.800] | 0.858 [0.843, 0.873] | 0.926 [0.918, 0.935] | 0.510 · 0.593 | 0.975 · 0.995 | 0.970 · 0.991 | 0.990 · 0.996 | 0.500 · 0.720 |
| **six-head CNN, AdamW, UPGrad** | 0.914 [0.899, 0.929] | 0.973 [0.968, 0.978] | 0.988 [0.986, 0.991] | 0.665 · 0.696 | 0.960 · 0.998 | 0.990 · 0.999 | 0.990 · 0.998 | 0.965 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.613 [0.599, 0.627] | 0.449 [0.434, 0.473] | 0.650 [0.637, 0.663] | 0.669 · 0.579 | 0.662 · 0.601 | 0.526 · 0.529 | 0.537 · 0.236 | 0.688 · 0.407 |
| **six-head CNN, AdamW, MGDA** | 0.602 [0.590, 0.615] | 0.488 [0.471, 0.509] | 0.659 [0.647, 0.671] | 0.528 · 0.582 | 0.709 · 0.649 | 0.532 · 0.428 | 0.550 · 0.270 | 0.666 · 0.431 |
| **six-head CNN, AdamW, MGDA-GN** | 0.632 [0.613, 0.650] | 0.468 [0.446, 0.493] | 0.664 [0.650, 0.678] | 0.661 · 0.564 | 0.670 · 0.590 | 0.557 · 0.512 | 0.520 · 0.220 | 0.668 · 0.430 |
| **six-head CNN, AdamW, MGDA-LN** | 0.611 [0.594, 0.627] | 0.492 [0.472, 0.517] | 0.669 [0.654, 0.684] | 0.620 · 0.577 | 0.678 · 0.631 | 0.564 · 0.537 | 0.529 · 0.198 | 0.691 · 0.449 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.598 [0.580, 0.617] | 0.459 [0.442, 0.485] | 0.646 [0.632, 0.661] | 0.516 · 0.493 | 0.661 · 0.643 | 0.583 · 0.565 | 0.517 · 0.216 | 0.693 · 0.476 |
| **six-head CNN, AdamW, SVD-PGA** | 0.668 [0.653, 0.683] | 0.472 [0.453, 0.494] | 0.675 [0.664, 0.686] | 0.679 · 0.584 | 0.709 · 0.595 | 0.637 · 0.573 | 0.522 · 0.214 | 0.713 · 0.446 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.613 [0.594, 0.629] | 0.458 [0.444, 0.482] | 0.645 [0.632, 0.658] | 0.651 · 0.524 | 0.701 · 0.602 | 0.424 · 0.312 | 0.569 · 0.219 | 0.699 · 0.434 |
| **six-head CNN, AdamW, UPGrad** | 0.625 [0.610, 0.641] | 0.482 [0.458, 0.514] | 0.670 [0.656, 0.685] | 0.661 · 0.568 | 0.701 · 0.629 | 0.540 · 0.552 | 0.542 · 0.242 | 0.704 · 0.440 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.508 · 0.477 | 0.436 · 0.470 | 0.537 · 0.110 |
| **six-head CNN, AdamW, MGDA** | 0.519 · 0.453 | 0.431 · 0.552 | 0.497 · 0.112 |
| **six-head CNN, AdamW, MGDA-GN** | 0.569 · 0.476 | 0.436 · 0.504 | 0.499 · 0.135 |
| **six-head CNN, AdamW, MGDA-LN** | 0.492 · 0.512 | 0.445 · 0.541 | 0.513 · 0.143 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.505 · 0.519 | 0.469 · 0.539 | 0.499 · 0.122 |
| **six-head CNN, AdamW, SVD-PGA** | 0.577 · 0.472 | 0.487 · 0.497 | 0.491 · 0.114 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.554 · 0.489 | 0.450 · 0.505 | 0.435 · 0.101 |
| **six-head CNN, AdamW, UPGrad** | 0.488 · 0.432 | 0.449 · 0.534 | 0.491 · 0.120 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.683 [0.669, 0.697] | 0.429 [0.413, 0.453] | 0.719 [0.708, 0.730] | 0.775 · 0.574 | 0.769 · 0.592 | 0.535 · 0.515 | 0.630 · 0.225 | 0.722 · 0.396 |
| **six-head CNN, AdamW, MGDA** | 0.683 [0.672, 0.695] | 0.472 [0.454, 0.495] | 0.740 [0.730, 0.750] | 0.673 · 0.580 | 0.799 · 0.642 | 0.558 · 0.388 | 0.622 · 0.235 | 0.747 · 0.429 |
| **six-head CNN, AdamW, MGDA-GN** | 0.670 [0.653, 0.687] | 0.355 [0.345, 0.372] | 0.690 [0.678, 0.702] | 0.758 · 0.556 | 0.747 · 0.578 | 0.608 · 0.504 | 0.432 · 0.110 | 0.752 · 0.425 |
| **six-head CNN, AdamW, MGDA-LN** | 0.654 [0.638, 0.669] | 0.468 [0.447, 0.492] | 0.728 [0.714, 0.742] | 0.725 · 0.570 | 0.728 · 0.602 | 0.577 · 0.528 | 0.616 · 0.185 | 0.649 · 0.435 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.665 [0.648, 0.682] | 0.432 [0.413, 0.457] | 0.720 [0.706, 0.734] | 0.622 · 0.476 | 0.700 · 0.636 | 0.601 · 0.553 | 0.610 · 0.202 | 0.770 · 0.472 |
| **six-head CNN, AdamW, SVD-PGA** | 0.735 [0.721, 0.749] | 0.457 [0.439, 0.479] | 0.748 [0.738, 0.758] | 0.760 · 0.574 | 0.795 · 0.583 | 0.678 · 0.568 | 0.575 · 0.198 | 0.795 · 0.441 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.679 [0.663, 0.693] | 0.432 [0.418, 0.456] | 0.705 [0.694, 0.716] | 0.744 · 0.509 | 0.791 · 0.592 | 0.500 · 0.296 | 0.647 · 0.204 | 0.699 · 0.400 |
| **six-head CNN, AdamW, UPGrad** | 0.705 [0.690, 0.720] | 0.471 [0.447, 0.501] | 0.753 [0.741, 0.765] | 0.754 · 0.556 | 0.791 · 0.624 | 0.573 · 0.544 | 0.633 · 0.231 | 0.791 · 0.438 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.508 · 0.477 | 0.464 · 0.005 | 0.436 · 0.470 | 0.537 · 0.110 |
| **six-head CNN, AdamW, MGDA** | 0.519 · 0.453 | 0.466 · 0.004 | 0.431 · 0.552 | 0.497 · 0.112 |
| **six-head CNN, AdamW, MGDA-GN** | 0.569 · 0.476 | 0.400 · 0.005 | 0.436 · 0.504 | 0.499 · 0.135 |
| **six-head CNN, AdamW, MGDA-LN** | 0.492 · 0.512 | 0.376 · 0.004 | 0.445 · 0.541 | 0.513 · 0.143 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.505 · 0.519 | 0.420 · 0.004 | 0.469 · 0.539 | 0.499 · 0.122 |
| **six-head CNN, AdamW, SVD-PGA** | 0.577 · 0.472 | 0.490 · 0.004 | 0.487 · 0.497 | 0.491 · 0.114 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.554 · 0.489 | 0.448 · 0.004 | 0.450 · 0.505 | 0.435 · 0.101 |
| **six-head CNN, AdamW, UPGrad** | 0.488 · 0.432 | 0.496 · 0.004 | 0.449 · 0.534 | 0.491 · 0.120 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.689 [0.675, 0.703] | 0.849 [0.842, 0.856] | 0.757 [0.745, 0.768] | 0.680 · 0.850 | 0.669 · 0.872 | 0.722 · 0.909 | 0.679 · 0.805 | 0.711 · 0.856 |
| **six-head CNN, AdamW, MGDA** | 0.688 [0.678, 0.698] | 0.832 [0.822, 0.843] | 0.748 [0.738, 0.757] | 0.656 · 0.833 | 0.676 · 0.851 | 0.773 · 0.905 | 0.669 · 0.775 | 0.690 · 0.874 |
| **six-head CNN, AdamW, MGDA-GN** | 0.705 [0.691, 0.718] | 0.858 [0.848, 0.870] | 0.771 [0.761, 0.780] | 0.673 · 0.881 | 0.677 · 0.860 | 0.755 · 0.913 | 0.671 · 0.809 | 0.739 · 0.850 |
| **six-head CNN, AdamW, MGDA-LN** | 0.685 [0.668, 0.702] | 0.836 [0.826, 0.846] | 0.747 [0.733, 0.761] | 0.606 · 0.844 | 0.673 · 0.844 | 0.774 · 0.913 | 0.710 · 0.802 | 0.712 · 0.863 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.664 [0.649, 0.679] | 0.824 [0.814, 0.836] | 0.735 [0.723, 0.749] | 0.633 · 0.829 | 0.635 · 0.840 | 0.719 · 0.908 | 0.667 · 0.759 | 0.697 · 0.858 |
| **six-head CNN, AdamW, SVD-PGA** | 0.668 [0.653, 0.684] | 0.836 [0.821, 0.850] | 0.744 [0.731, 0.758] | 0.628 · 0.823 | 0.684 · 0.851 | 0.675 · 0.898 | 0.662 · 0.795 | 0.702 · 0.873 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.701 [0.687, 0.715] | 0.849 [0.839, 0.859] | 0.762 [0.749, 0.773] | 0.645 · 0.842 | 0.681 · 0.880 | 0.766 · 0.907 | 0.681 · 0.795 | 0.728 · 0.836 |
| **six-head CNN, AdamW, UPGrad** | 0.695 [0.678, 0.712] | 0.842 [0.834, 0.851] | 0.755 [0.743, 0.767] | 0.623 · 0.848 | 0.684 · 0.869 | 0.784 · 0.901 | 0.715 · 0.805 | 0.698 · 0.869 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.495 · 0.573 | 0.496 · 0.960 | 0.511 · 0.351 | 0.496 · 0.723 |
| **six-head CNN, AdamW, MGDA** | 0.461 · 0.517 | 0.545 · 0.949 | 0.514 · 0.371 | 0.496 · 0.661 |
| **six-head CNN, AdamW, MGDA-GN** | 0.508 · 0.577 | 0.605 · 0.959 | 0.520 · 0.412 | 0.510 · 0.700 |
| **six-head CNN, AdamW, MGDA-LN** | 0.510 · 0.558 | 0.483 · 0.953 | 0.518 · 0.412 | 0.527 · 0.686 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.491 · 0.533 | 0.539 · 0.949 | 0.525 · 0.428 | 0.452 · 0.661 |
| **six-head CNN, AdamW, SVD-PGA** | 0.469 · 0.517 | 0.496 · 0.963 | 0.518 · 0.362 | 0.458 · 0.661 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.487 · 0.545 | 0.498 · 0.955 | 0.533 · 0.438 | 0.532 · 0.711 |
| **six-head CNN, AdamW, UPGrad** | 0.532 · 0.591 | 0.494 · 0.947 | 0.533 · 0.425 | 0.511 · 0.688 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.581 [0.563, 0.599] | 0.649 [0.632, 0.670] | 0.643 [0.626, 0.660] | 0.610 · 0.723 | 0.518 · 0.648 | 0.590 · 0.778 | 0.575 · 0.606 | 0.630 · 0.552 |
| **six-head CNN, AdamW, MGDA** | 0.595 [0.583, 0.607] | 0.630 [0.612, 0.655] | 0.642 [0.630, 0.653] | 0.566 · 0.720 | 0.578 · 0.630 | 0.696 · 0.765 | 0.562 · 0.567 | 0.603 · 0.604 |
| **six-head CNN, AdamW, MGDA-GN** | 0.607 [0.590, 0.623] | 0.656 [0.637, 0.679] | 0.659 [0.646, 0.672] | 0.602 · 0.739 | 0.577 · 0.646 | 0.649 · 0.763 | 0.554 · 0.591 | 0.639 · 0.581 |
| **six-head CNN, AdamW, MGDA-LN** | 0.595 [0.575, 0.614] | 0.627 [0.604, 0.653] | 0.641 [0.622, 0.659] | 0.489 · 0.672 | 0.617 · 0.662 | 0.701 · 0.791 | 0.593 · 0.579 | 0.662 · 0.561 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.578 [0.559, 0.597] | 0.613 [0.591, 0.640] | 0.627 [0.609, 0.644] | 0.536 · 0.689 | 0.591 · 0.677 | 0.596 · 0.773 | 0.568 · 0.517 | 0.661 · 0.556 |
| **six-head CNN, AdamW, SVD-PGA** | 0.549 [0.530, 0.568] | 0.615 [0.592, 0.643] | 0.627 [0.607, 0.645] | 0.532 · 0.665 | 0.578 · 0.601 | 0.522 · 0.734 | 0.518 · 0.565 | 0.615 · 0.598 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.604 [0.588, 0.621] | 0.642 [0.617, 0.671] | 0.653 [0.635, 0.669] | 0.565 · 0.715 | 0.577 · 0.680 | 0.689 · 0.782 | 0.545 · 0.567 | 0.638 · 0.574 |
| **six-head CNN, AdamW, UPGrad** | 0.609 [0.588, 0.628] | 0.642 [0.619, 0.668] | 0.645 [0.628, 0.662] | 0.533 · 0.678 | 0.578 · 0.654 | 0.710 · 0.759 | 0.622 · 0.618 | 0.649 · 0.612 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.495 · 0.573 | 0.511 · 0.351 | 0.496 · 0.723 |
| **six-head CNN, AdamW, MGDA** | 0.461 · 0.517 | 0.514 · 0.371 | 0.496 · 0.661 |
| **six-head CNN, AdamW, MGDA-GN** | 0.508 · 0.577 | 0.520 · 0.412 | 0.510 · 0.700 |
| **six-head CNN, AdamW, MGDA-LN** | 0.510 · 0.558 | 0.518 · 0.412 | 0.527 · 0.686 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.491 · 0.533 | 0.525 · 0.428 | 0.452 · 0.661 |
| **six-head CNN, AdamW, SVD-PGA** | 0.469 · 0.517 | 0.518 · 0.362 | 0.458 · 0.661 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.487 · 0.545 | 0.533 · 0.438 | 0.532 · 0.711 |
| **six-head CNN, AdamW, UPGrad** | 0.532 · 0.591 | 0.533 · 0.425 | 0.511 · 0.688 |
