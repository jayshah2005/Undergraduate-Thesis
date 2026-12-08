# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.0001`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, MGDA: seed 0 on folds 1, 3; seeds 0–4 on folds 2, 4, 5
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3
- six-head CNN, AdamW, UPGrad: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.898 [0.885, 0.910] | 0.967 [0.962, 0.972] | 0.985 [0.982, 0.988] | 0.605 · 0.633 | 0.990 · 1.000 | 0.995 · 1.000 | 0.975 · 0.999 | 0.925 · 0.997 |
| **six-head CNN, AdamW, MGDA** | 0.855 [0.840, 0.870] | 0.931 [0.921, 0.941] | 0.971 [0.966, 0.976] | 0.485 · 0.583 | 0.970 · 0.996 | 0.980 · 0.989 | 0.955 · 0.988 | 0.885 · 0.996 |
| **six-head CNN, AdamW, MGDA-GN** | 0.858 [0.845, 0.870] | 0.934 [0.922, 0.946] | 0.969 [0.963, 0.976] | 0.525 · 0.645 | 0.885 · 0.977 | 0.950 · 0.990 | 0.985 · 0.998 | 0.945 · 0.999 |
| **six-head CNN, AdamW, MGDA-LN** | 0.874 [0.857, 0.890] | 0.943 [0.931, 0.954] | 0.974 [0.969, 0.980] | 0.660 · 0.699 | 0.905 · 0.968 | 0.908 · 0.982 | 0.975 · 0.997 | 0.920 · 0.983 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.861 [0.844, 0.877] | 0.898 [0.882, 0.917] | 0.954 [0.947, 0.962] | 0.690 · 0.695 | 0.905 · 0.994 | 0.928 · 0.989 | 0.965 · 0.992 | 0.815 · 0.970 |
| **six-head CNN, AdamW, SVD-PGA** | 0.867 [0.857, 0.877] | 0.935 [0.925, 0.945] | 0.971 [0.965, 0.976] | 0.480 · 0.483 | 0.980 · 0.993 | 0.980 · 0.994 | 0.995 · 0.999 | 0.900 · 0.971 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.872 [0.859, 0.886] | 0.941 [0.929, 0.953] | 0.973 [0.966, 0.979] | 0.590 · 0.654 | 0.995 · 1.000 | 0.985 · 0.998 | 0.955 · 0.977 | 0.835 · 0.939 |
| **six-head CNN, AdamW, UPGrad** | 0.857 [0.843, 0.872] | 0.950 [0.943, 0.956] | 0.979 [0.976, 0.982] | 0.460 · 0.587 | 0.965 · 0.999 | 0.980 · 0.999 | 0.915 · 0.991 | 0.965 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.600 [0.586, 0.615] | 0.469 [0.448, 0.498] | 0.665 [0.653, 0.677] | 0.545 · 0.538 | 0.717 · 0.612 | 0.500 · 0.499 | 0.510 · 0.201 | 0.679 · 0.444 |
| **six-head CNN, AdamW, MGDA** | 0.592 [0.579, 0.605] | 0.465 [0.450, 0.484] | 0.637 [0.625, 0.649] | 0.500 · 0.490 | 0.697 · 0.627 | 0.526 · 0.537 | 0.533 · 0.239 | 0.700 · 0.462 |
| **six-head CNN, AdamW, MGDA-GN** | 0.605 [0.585, 0.624] | 0.477 [0.451, 0.510] | 0.663 [0.647, 0.680] | 0.626 · 0.530 | 0.697 · 0.600 | 0.510 · 0.601 | 0.522 · 0.231 | 0.706 · 0.435 |
| **six-head CNN, AdamW, MGDA-LN** | 0.643 [0.624, 0.662] | 0.455 [0.434, 0.485] | 0.660 [0.644, 0.675] | 0.680 · 0.555 | 0.693 · 0.618 | 0.640 · 0.563 | 0.503 · 0.214 | 0.661 · 0.502 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.584 [0.566, 0.600] | 0.428 [0.406, 0.456] | 0.608 [0.588, 0.627] | 0.477 · 0.494 | 0.668 · 0.648 | 0.517 · 0.556 | 0.529 · 0.194 | 0.751 · 0.481 |
| **six-head CNN, AdamW, SVD-PGA** | 0.614 [0.595, 0.632] | 0.406 [0.392, 0.429] | 0.632 [0.618, 0.647] | 0.506 · 0.324 | 0.701 · 0.606 | 0.565 · 0.577 | 0.540 · 0.236 | 0.641 · 0.418 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.596 [0.577, 0.615] | 0.457 [0.437, 0.482] | 0.653 [0.638, 0.666] | 0.563 · 0.556 | 0.701 · 0.593 | 0.507 · 0.497 | 0.465 · 0.199 | 0.686 · 0.457 |
| **six-head CNN, AdamW, UPGrad** | 0.629 [0.614, 0.643] | 0.490 [0.464, 0.521] | 0.679 [0.663, 0.696] | 0.500 · 0.571 | 0.709 · 0.597 | 0.575 · 0.536 | 0.519 · 0.239 | 0.695 · 0.456 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.499 · 0.536 | 0.473 · 0.486 | 0.546 · 0.148 |
| **six-head CNN, AdamW, MGDA** | 0.500 · 0.420 | 0.444 · 0.547 | 0.539 · 0.126 |
| **six-head CNN, AdamW, MGDA-GN** | 0.516 · 0.509 | 0.430 · 0.517 | 0.533 · 0.151 |
| **six-head CNN, AdamW, MGDA-LN** | 0.495 · 0.445 | 0.489 · 0.491 | 0.492 · 0.107 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.546 · 0.421 | 0.414 · 0.520 | 0.513 · 0.125 |
| **six-head CNN, AdamW, SVD-PGA** | 0.556 · 0.522 | 0.469 · 0.492 | 0.553 · 0.115 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.528 · 0.466 | 0.454 · 0.489 | 0.547 · 0.182 |
| **six-head CNN, AdamW, UPGrad** | 0.594 · 0.573 | 0.454 · 0.523 | 0.539 · 0.177 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.664 [0.650, 0.677] | 0.442 [0.422, 0.471] | 0.725 [0.714, 0.736] | 0.662 · 0.518 | 0.803 · 0.601 | 0.500 · 0.489 | 0.585 · 0.193 | 0.732 · 0.433 |
| **six-head CNN, AdamW, MGDA** | 0.664 [0.651, 0.677] | 0.442 [0.426, 0.462] | 0.714 [0.704, 0.725] | 0.591 · 0.466 | 0.783 · 0.616 | 0.535 · 0.520 | 0.627 · 0.225 | 0.781 · 0.458 |
| **six-head CNN, AdamW, MGDA-GN** | 0.669 [0.650, 0.688] | 0.452 [0.424, 0.487] | 0.721 [0.705, 0.735] | 0.691 · 0.510 | 0.772 · 0.585 | 0.516 · 0.590 | 0.609 · 0.217 | 0.790 · 0.431 |
| **six-head CNN, AdamW, MGDA-LN** | 0.724 [0.707, 0.741] | 0.445 [0.424, 0.475] | 0.749 [0.737, 0.760] | 0.769 · 0.545 | 0.779 · 0.607 | 0.700 · 0.555 | 0.585 · 0.200 | 0.747 · 0.499 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.628 [0.610, 0.645] | 0.398 [0.374, 0.428] | 0.671 [0.654, 0.688] | 0.531 · 0.470 | 0.737 · 0.622 | 0.526 · 0.548 | 0.622 · 0.183 | 0.747 · 0.468 |
| **six-head CNN, AdamW, SVD-PGA** | 0.655 [0.638, 0.673] | 0.347 [0.333, 0.369] | 0.664 [0.650, 0.676] | 0.504 · 0.247 | 0.773 · 0.591 | 0.584 · 0.565 | 0.596 · 0.219 | 0.716 · 0.412 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.632 [0.614, 0.650] | 0.398 [0.378, 0.427] | 0.693 [0.680, 0.707] | 0.661 · 0.547 | 0.791 · 0.580 | 0.510 · 0.490 | 0.437 · 0.126 | 0.724 · 0.433 |
| **six-head CNN, AdamW, UPGrad** | 0.668 [0.652, 0.683] | 0.470 [0.444, 0.500] | 0.744 [0.732, 0.755] | 0.613 · 0.569 | 0.799 · 0.590 | 0.608 · 0.528 | 0.565 · 0.225 | 0.637 · 0.440 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.499 · 0.536 | 0.456 · 0.005 | 0.473 · 0.486 | 0.546 · 0.148 |
| **six-head CNN, AdamW, MGDA** | 0.500 · 0.420 | 0.450 · 0.004 | 0.444 · 0.547 | 0.539 · 0.126 |
| **six-head CNN, AdamW, MGDA-GN** | 0.516 · 0.509 | 0.480 · 0.004 | 0.430 · 0.517 | 0.533 · 0.151 |
| **six-head CNN, AdamW, MGDA-LN** | 0.495 · 0.445 | 0.484 · 0.007 | 0.489 · 0.491 | 0.492 · 0.107 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.546 · 0.421 | 0.378 · 0.004 | 0.414 · 0.520 | 0.513 · 0.125 |
| **six-head CNN, AdamW, SVD-PGA** | 0.556 · 0.522 | 0.388 · 0.004 | 0.469 · 0.492 | 0.553 · 0.115 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.528 · 0.466 | 0.400 · 0.004 | 0.454 · 0.489 | 0.547 · 0.182 |
| **six-head CNN, AdamW, UPGrad** | 0.594 · 0.573 | 0.373 · 0.005 | 0.454 · 0.523 | 0.539 · 0.177 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.686 [0.673, 0.698] | 0.846 [0.838, 0.854] | 0.748 [0.738, 0.758] | 0.659 · 0.832 | 0.672 · 0.866 | 0.753 · 0.913 | 0.673 · 0.799 | 0.697 · 0.878 |
| **six-head CNN, AdamW, MGDA** | 0.672 [0.656, 0.688] | 0.842 [0.832, 0.851] | 0.747 [0.735, 0.759] | 0.610 · 0.838 | 0.663 · 0.855 | 0.665 · 0.884 | 0.683 · 0.783 | 0.726 · 0.880 |
| **six-head CNN, AdamW, MGDA-GN** | 0.687 [0.671, 0.704] | 0.840 [0.832, 0.848] | 0.747 [0.735, 0.760] | 0.689 · 0.825 | 0.626 · 0.812 | 0.718 · 0.903 | 0.688 · 0.798 | 0.708 · 0.876 |
| **six-head CNN, AdamW, MGDA-LN** | 0.684 [0.668, 0.699] | 0.835 [0.826, 0.844] | 0.740 [0.728, 0.751] | 0.705 · 0.817 | 0.685 · 0.857 | 0.679 · 0.880 | 0.685 · 0.792 | 0.669 · 0.876 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.678 [0.659, 0.697] | 0.829 [0.818, 0.842] | 0.738 [0.723, 0.753] | 0.660 · 0.849 | 0.658 · 0.807 | 0.695 · 0.883 | 0.685 · 0.802 | 0.720 · 0.880 |
| **six-head CNN, AdamW, SVD-PGA** | 0.683 [0.668, 0.697] | 0.837 [0.830, 0.844] | 0.742 [0.730, 0.754] | 0.668 · 0.857 | 0.675 · 0.795 | 0.701 · 0.903 | 0.702 · 0.823 | 0.701 · 0.870 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.695 [0.679, 0.710] | 0.840 [0.831, 0.849] | 0.754 [0.740, 0.767] | 0.597 · 0.824 | 0.702 · 0.859 | 0.729 · 0.909 | 0.683 · 0.802 | 0.710 · 0.864 |
| **six-head CNN, AdamW, UPGrad** | 0.693 [0.678, 0.708] | 0.859 [0.852, 0.866] | 0.764 [0.754, 0.774] | 0.614 · 0.862 | 0.683 · 0.859 | 0.739 · 0.903 | 0.671 · 0.798 | 0.727 · 0.873 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.471 · 0.517 | 0.498 · 0.966 | 0.513 · 0.363 | 0.502 · 0.687 |
| **six-head CNN, AdamW, MGDA** | 0.510 · 0.613 | 0.490 · 0.953 | 0.531 · 0.362 | 0.446 · 0.657 |
| **six-head CNN, AdamW, MGDA-GN** | 0.527 · 0.595 | 0.551 · 0.958 | 0.526 · 0.378 | 0.505 · 0.688 |
| **six-head CNN, AdamW, MGDA-LN** | 0.559 · 0.584 | 0.498 · 0.953 | 0.498 · 0.365 | 0.451 · 0.681 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.506 · 0.533 | 0.537 · 0.953 | 0.543 · 0.411 | 0.493 · 0.668 |
| **six-head CNN, AdamW, SVD-PGA** | 0.484 · 0.548 | 0.485 · 0.964 | 0.517 · 0.412 | 0.489 · 0.675 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.535 · 0.564 | 0.498 · 0.953 | 0.541 · 0.459 | 0.509 · 0.712 |
| **six-head CNN, AdamW, UPGrad** | 0.506 · 0.557 | 0.498 · 0.966 | 0.530 · 0.422 | 0.493 · 0.711 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.587 [0.571, 0.603] | 0.629 [0.608, 0.653] | 0.631 [0.616, 0.645] | 0.579 · 0.726 | 0.559 · 0.616 | 0.635 · 0.796 | 0.569 · 0.574 | 0.631 · 0.652 |
| **six-head CNN, AdamW, MGDA** | 0.572 [0.553, 0.590] | 0.622 [0.600, 0.650] | 0.631 [0.613, 0.648] | 0.547 · 0.699 | 0.575 · 0.655 | 0.507 · 0.712 | 0.575 · 0.552 | 0.639 · 0.603 |
| **six-head CNN, AdamW, MGDA-GN** | 0.602 [0.581, 0.623] | 0.640 [0.622, 0.662] | 0.638 [0.618, 0.657] | 0.641 · 0.744 | 0.576 · 0.595 | 0.584 · 0.754 | 0.566 · 0.586 | 0.633 · 0.634 |
| **six-head CNN, AdamW, MGDA-LN** | 0.592 [0.573, 0.610] | 0.630 [0.609, 0.654] | 0.623 [0.606, 0.640] | 0.668 · 0.728 | 0.583 · 0.653 | 0.522 · 0.684 | 0.597 · 0.576 | 0.588 · 0.649 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.585 [0.564, 0.607] | 0.620 [0.596, 0.651] | 0.629 [0.608, 0.649] | 0.576 · 0.725 | 0.602 · 0.606 | 0.552 · 0.697 | 0.574 · 0.575 | 0.667 · 0.646 |
| **six-head CNN, AdamW, SVD-PGA** | 0.574 [0.556, 0.591] | 0.636 [0.618, 0.660] | 0.639 [0.621, 0.656] | 0.580 · 0.759 | 0.587 · 0.621 | 0.549 · 0.787 | 0.594 · 0.611 | 0.605 · 0.603 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.608 [0.588, 0.629] | 0.653 [0.629, 0.679] | 0.653 [0.634, 0.672] | 0.567 · 0.741 | 0.630 · 0.644 | 0.593 · 0.803 | 0.559 · 0.613 | 0.619 · 0.612 |
| **six-head CNN, AdamW, UPGrad** | 0.607 [0.588, 0.625] | 0.654 [0.633, 0.678] | 0.650 [0.634, 0.666] | 0.569 · 0.742 | 0.572 · 0.604 | 0.645 · 0.737 | 0.577 · 0.552 | 0.627 · 0.604 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.471 · 0.517 | 0.513 · 0.363 | 0.502 · 0.687 |
| **six-head CNN, AdamW, MGDA** | 0.510 · 0.613 | 0.531 · 0.362 | 0.446 · 0.657 |
| **six-head CNN, AdamW, MGDA-GN** | 0.527 · 0.595 | 0.526 · 0.378 | 0.505 · 0.688 |
| **six-head CNN, AdamW, MGDA-LN** | 0.559 · 0.584 | 0.498 · 0.365 | 0.451 · 0.681 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.506 · 0.533 | 0.543 · 0.411 | 0.493 · 0.668 |
| **six-head CNN, AdamW, SVD-PGA** | 0.484 · 0.548 | 0.517 · 0.412 | 0.489 · 0.675 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.535 · 0.564 | 0.541 · 0.459 | 0.509 · 0.712 |
| **six-head CNN, AdamW, UPGrad** | 0.506 · 0.557 | 0.530 · 0.422 | 0.493 · 0.711 |
