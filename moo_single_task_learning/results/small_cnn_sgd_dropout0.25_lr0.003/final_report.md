# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, MGDA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.904 [0.891, 0.917] | 0.916 [0.898, 0.934] | 0.971 [0.965, 0.977] | 0.645 · 0.652 | 0.960 · 0.989 | 0.995 · 1.000 | 0.975 · 0.976 | 0.945 · 0.976 |
| **six-head CNN, SGD, MGDA** | 0.879 [0.863, 0.895] | 0.944 [0.934, 0.953] | 0.975 [0.970, 0.980] | 0.630 · 0.692 | 0.915 · 0.991 | 0.995 · 1.000 | 0.915 · 0.983 | 0.940 · 0.989 |
| **six-head CNN, SGD, MGDA-GN** | 0.874 [0.858, 0.889] | 0.949 [0.941, 0.957] | 0.976 [0.971, 0.980] | 0.560 · 0.631 | 0.900 · 0.991 | 0.995 · 1.000 | 0.930 · 0.959 | 0.985 · 0.999 |
| **six-head CNN, SGD, MGDA-LN** | 0.872 [0.858, 0.886] | 0.940 [0.929, 0.952] | 0.974 [0.969, 0.978] | 0.535 · 0.537 | 0.960 · 0.996 | 0.959 · 0.974 | 0.945 · 0.982 | 0.960 · 1.000 |
| **six-head CNN, SGD, MGDA-LGN** | 0.877 [0.863, 0.890] | 0.956 [0.949, 0.963] | 0.981 [0.977, 0.984] | 0.550 · 0.622 | 0.920 · 0.987 | 0.995 · 1.000 | 0.955 · 0.981 | 0.965 · 1.000 |
| **six-head CNN, SGD, SVD-PGA** | 0.887 [0.873, 0.900] | 0.933 [0.925, 0.941] | 0.970 [0.965, 0.974] | 0.590 · 0.641 | 0.980 · 0.997 | 0.995 · 0.999 | 0.885 · 0.954 | 0.985 · 1.000 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.891 [0.877, 0.904] | 0.944 [0.937, 0.951] | 0.976 [0.973, 0.980] | 0.560 · 0.647 | 0.970 · 0.998 | 0.995 · 1.000 | 0.945 · 0.979 | 0.985 · 0.998 |
| **six-head CNN, SGD, UPGrad** | 0.904 [0.892, 0.915] | 0.967 [0.962, 0.973] | 0.985 [0.982, 0.988] | 0.615 · 0.675 | 0.985 · 0.997 | 0.990 · 1.000 | 0.995 · 0.995 | 0.935 · 0.997 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.617 [0.603, 0.629] | 0.509 [0.486, 0.535] | 0.689 [0.676, 0.702] | 0.654 · 0.591 | 0.701 · 0.607 | 0.521 · 0.516 | 0.533 · 0.235 | 0.673 · 0.432 |
| **six-head CNN, SGD, MGDA** | 0.575 [0.561, 0.590] | 0.446 [0.424, 0.474] | 0.633 [0.621, 0.646] | 0.453 · 0.367 | 0.709 · 0.620 | 0.500 · 0.445 | 0.552 · 0.206 | 0.663 · 0.468 |
| **six-head CNN, SGD, MGDA-GN** | 0.646 [0.630, 0.662] | 0.444 [0.427, 0.470] | 0.665 [0.649, 0.681] | 0.557 · 0.490 | 0.709 · 0.626 | 0.684 · 0.522 | 0.503 · 0.262 | 0.708 · 0.431 |
| **six-head CNN, SGD, MGDA-LN** | 0.618 [0.599, 0.637] | 0.480 [0.458, 0.510] | 0.675 [0.660, 0.689] | 0.669 · 0.548 | 0.705 · 0.604 | 0.499 · 0.507 | 0.551 · 0.269 | 0.655 · 0.431 |
| **six-head CNN, SGD, MGDA-LGN** | 0.613 [0.594, 0.632] | 0.451 [0.425, 0.489] | 0.661 [0.643, 0.680] | 0.659 · 0.522 | 0.709 · 0.622 | 0.477 · 0.464 | 0.554 · 0.241 | 0.696 · 0.452 |
| **six-head CNN, SGD, SVD-PGA** | 0.663 [0.646, 0.680] | 0.476 [0.448, 0.516] | 0.685 [0.665, 0.705] | 0.587 · 0.529 | 0.709 · 0.617 | 0.679 · 0.521 | 0.544 · 0.265 | 0.713 · 0.434 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.658 [0.639, 0.676] | 0.476 [0.450, 0.513] | 0.686 [0.667, 0.706] | 0.605 · 0.532 | 0.713 · 0.609 | 0.674 · 0.478 | 0.532 · 0.264 | 0.713 · 0.422 |
| **six-head CNN, SGD, UPGrad** | 0.617 [0.603, 0.631] | 0.497 [0.473, 0.528] | 0.682 [0.669, 0.693] | 0.621 · 0.589 | 0.701 · 0.576 | 0.494 · 0.498 | 0.574 · 0.238 | 0.708 · 0.442 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.507 · 0.509 | 0.423 · 0.550 | 0.516 · 0.111 |
| **six-head CNN, SGD, MGDA** | 0.529 · 0.470 | 0.484 · 0.487 | 0.454 · 0.112 |
| **six-head CNN, SGD, MGDA-GN** | 0.514 · 0.407 | 0.493 · 0.463 | 0.487 · 0.189 |
| **six-head CNN, SGD, MGDA-LN** | 0.492 · 0.451 | 0.469 · 0.516 | 0.510 · 0.130 |
| **six-head CNN, SGD, MGDA-LGN** | 0.495 · 0.382 | 0.446 · 0.495 | 0.493 · 0.163 |
| **six-head CNN, SGD, SVD-PGA** | 0.518 · 0.449 | 0.525 · 0.520 | 0.530 · 0.150 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.513 · 0.434 | 0.520 · 0.510 | 0.512 · 0.163 |
| **six-head CNN, SGD, UPGrad** | 0.509 · 0.555 | 0.462 · 0.527 | 0.522 · 0.117 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.675 [0.662, 0.688] | 0.482 [0.460, 0.508] | 0.749 [0.737, 0.760] | 0.759 · 0.588 | 0.688 · 0.573 | 0.573 · 0.513 | 0.627 · 0.220 | 0.717 · 0.415 |
| **six-head CNN, SGD, MGDA** | 0.622 [0.607, 0.636] | 0.406 [0.387, 0.438] | 0.705 [0.694, 0.717] | 0.491 · 0.282 | 0.788 · 0.608 | 0.500 · 0.440 | 0.620 · 0.194 | 0.712 · 0.464 |
| **six-head CNN, SGD, MGDA-GN** | 0.729 [0.713, 0.745] | 0.431 [0.413, 0.455] | 0.746 [0.733, 0.760] | 0.655 · 0.459 | 0.795 · 0.611 | 0.753 · 0.513 | 0.585 · 0.250 | 0.795 · 0.426 |
| **six-head CNN, SGD, MGDA-LN** | 0.678 [0.660, 0.695] | 0.457 [0.435, 0.487] | 0.743 [0.729, 0.755] | 0.725 · 0.522 | 0.768 · 0.587 | 0.526 · 0.500 | 0.630 · 0.261 | 0.723 · 0.415 |
| **six-head CNN, SGD, MGDA-LGN** | 0.678 [0.661, 0.696] | 0.422 [0.396, 0.459] | 0.719 [0.703, 0.736] | 0.714 · 0.475 | 0.791 · 0.607 | 0.512 · 0.445 | 0.627 · 0.228 | 0.772 · 0.447 |
| **six-head CNN, SGD, SVD-PGA** | 0.740 [0.725, 0.756] | 0.458 [0.432, 0.495] | 0.756 [0.741, 0.771] | 0.672 · 0.486 | 0.799 · 0.603 | 0.749 · 0.514 | 0.611 · 0.249 | 0.798 · 0.429 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.726 [0.708, 0.744] | 0.460 [0.435, 0.499] | 0.756 [0.740, 0.772] | 0.691 · 0.504 | 0.743 · 0.585 | 0.737 · 0.470 | 0.605 · 0.253 | 0.798 · 0.417 |
| **six-head CNN, SGD, UPGrad** | 0.685 [0.672, 0.697] | 0.480 [0.458, 0.510] | 0.747 [0.737, 0.757] | 0.738 · 0.586 | 0.791 · 0.566 | 0.505 · 0.493 | 0.657 · 0.230 | 0.756 · 0.436 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.507 · 0.509 | 0.422 · 0.004 | 0.423 · 0.550 | 0.516 · 0.111 |
| **six-head CNN, SGD, MGDA** | 0.529 · 0.470 | 0.456 · 0.004 | 0.484 · 0.487 | 0.454 · 0.112 |
| **six-head CNN, SGD, MGDA-GN** | 0.514 · 0.407 | 0.476 · 0.004 | 0.493 · 0.463 | 0.487 · 0.189 |
| **six-head CNN, SGD, MGDA-LN** | 0.492 · 0.451 | 0.460 · 0.004 | 0.469 · 0.516 | 0.510 · 0.130 |
| **six-head CNN, SGD, MGDA-LGN** | 0.495 · 0.382 | 0.470 · 0.005 | 0.446 · 0.495 | 0.493 · 0.163 |
| **six-head CNN, SGD, SVD-PGA** | 0.518 · 0.449 | 0.470 · 0.005 | 0.525 · 0.520 | 0.530 · 0.150 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.513 · 0.434 | 0.454 · 0.004 | 0.520 · 0.510 | 0.512 · 0.163 |
| **six-head CNN, SGD, UPGrad** | 0.509 · 0.555 | 0.472 · 0.004 | 0.462 · 0.527 | 0.522 · 0.117 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.710 [0.697, 0.722] | 0.853 [0.844, 0.862] | 0.758 [0.747, 0.768] | 0.659 · 0.823 | 0.708 · 0.873 | 0.765 · 0.922 | 0.683 · 0.778 | 0.745 · 0.883 |
| **six-head CNN, SGD, MGDA** | 0.697 [0.684, 0.710] | 0.844 [0.837, 0.854] | 0.757 [0.746, 0.768] | 0.637 · 0.847 | 0.687 · 0.872 | 0.758 · 0.899 | 0.667 · 0.777 | 0.734 · 0.882 |
| **six-head CNN, SGD, MGDA-GN** | 0.689 [0.677, 0.701] | 0.848 [0.840, 0.856] | 0.757 [0.747, 0.768] | 0.674 · 0.843 | 0.684 · 0.870 | 0.737 · 0.905 | 0.662 · 0.791 | 0.707 · 0.870 |
| **six-head CNN, SGD, MGDA-LN** | 0.673 [0.658, 0.688] | 0.840 [0.830, 0.850] | 0.752 [0.739, 0.764] | 0.602 · 0.807 | 0.667 · 0.863 | 0.739 · 0.897 | 0.662 · 0.788 | 0.680 · 0.881 |
| **six-head CNN, SGD, MGDA-LGN** | 0.696 [0.681, 0.710] | 0.841 [0.832, 0.851] | 0.756 [0.743, 0.768] | 0.614 · 0.837 | 0.652 · 0.804 | 0.739 · 0.900 | 0.690 · 0.791 | 0.745 · 0.873 |
| **six-head CNN, SGD, SVD-PGA** | 0.686 [0.675, 0.697] | 0.850 [0.840, 0.860] | 0.759 [0.749, 0.769] | 0.654 · 0.825 | 0.684 · 0.875 | 0.755 · 0.906 | 0.658 · 0.791 | 0.696 · 0.878 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.688 [0.675, 0.701] | 0.844 [0.836, 0.854] | 0.761 [0.750, 0.770] | 0.667 · 0.841 | 0.684 · 0.871 | 0.756 · 0.911 | 0.673 · 0.792 | 0.689 · 0.865 |
| **six-head CNN, SGD, UPGrad** | 0.700 [0.690, 0.710] | 0.842 [0.834, 0.850] | 0.742 [0.733, 0.752] | 0.685 · 0.846 | 0.680 · 0.859 | 0.728 · 0.908 | 0.667 · 0.789 | 0.753 · 0.861 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.512 · 0.560 | 0.494 · 0.966 | 0.523 · 0.399 | 0.526 · 0.675 |
| **six-head CNN, SGD, MGDA** | 0.491 · 0.511 | 0.549 · 0.948 | 0.540 · 0.443 | 0.506 · 0.668 |
| **six-head CNN, SGD, MGDA-GN** | 0.491 · 0.554 | 0.490 · 0.965 | 0.519 · 0.420 | 0.479 · 0.716 |
| **six-head CNN, SGD, MGDA-LN** | 0.466 · 0.550 | 0.500 · 0.956 | 0.549 · 0.468 | 0.491 · 0.695 |
| **six-head CNN, SGD, MGDA-LGN** | 0.496 · 0.539 | 0.531 · 0.951 | 0.536 · 0.435 | 0.554 · 0.716 |
| **six-head CNN, SGD, SVD-PGA** | 0.476 · 0.550 | 0.494 · 0.966 | 0.512 · 0.411 | 0.494 · 0.714 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.473 · 0.546 | 0.483 · 0.951 | 0.517 · 0.431 | 0.508 · 0.731 |
| **six-head CNN, SGD, UPGrad** | 0.502 · 0.541 | 0.492 · 0.956 | 0.523 · 0.389 | 0.491 · 0.683 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.613 [0.597, 0.628] | 0.639 [0.617, 0.666] | 0.640 [0.623, 0.655] | 0.557 · 0.681 | 0.621 · 0.644 | 0.696 · 0.821 | 0.575 · 0.532 | 0.634 · 0.624 |
| **six-head CNN, SGD, MGDA** | 0.606 [0.590, 0.621] | 0.637 [0.616, 0.662] | 0.645 [0.629, 0.661] | 0.568 · 0.712 | 0.578 · 0.668 | 0.676 · 0.749 | 0.562 · 0.530 | 0.644 · 0.664 |
| **six-head CNN, SGD, MGDA-GN** | 0.595 [0.580, 0.610] | 0.659 [0.639, 0.682] | 0.654 [0.639, 0.670] | 0.608 · 0.752 | 0.578 · 0.624 | 0.635 · 0.769 | 0.548 · 0.568 | 0.630 · 0.668 |
| **six-head CNN, SGD, MGDA-LN** | 0.580 [0.561, 0.598] | 0.640 [0.618, 0.666] | 0.641 [0.622, 0.659] | 0.542 · 0.696 | 0.568 · 0.632 | 0.626 · 0.751 | 0.548 · 0.548 | 0.601 · 0.648 |
| **six-head CNN, SGD, MGDA-LGN** | 0.602 [0.586, 0.618] | 0.657 [0.640, 0.678] | 0.655 [0.638, 0.672] | 0.547 · 0.730 | 0.584 · 0.587 | 0.650 · 0.759 | 0.543 · 0.581 | 0.634 · 0.578 |
| **six-head CNN, SGD, SVD-PGA** | 0.597 [0.584, 0.611] | 0.659 [0.640, 0.682] | 0.653 [0.639, 0.667] | 0.585 · 0.730 | 0.578 · 0.686 | 0.675 · 0.776 | 0.549 · 0.577 | 0.621 · 0.604 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.597 [0.581, 0.612] | 0.667 [0.647, 0.692] | 0.662 [0.648, 0.675] | 0.605 · 0.744 | 0.578 · 0.671 | 0.661 · 0.796 | 0.561 · 0.565 | 0.612 · 0.660 |
| **six-head CNN, SGD, UPGrad** | 0.601 [0.588, 0.614] | 0.632 [0.614, 0.656] | 0.624 [0.611, 0.637] | 0.611 · 0.729 | 0.578 · 0.618 | 0.612 · 0.774 | 0.562 · 0.566 | 0.660 · 0.602 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.512 · 0.560 | 0.523 · 0.399 | 0.526 · 0.675 |
| **six-head CNN, SGD, MGDA** | 0.491 · 0.511 | 0.540 · 0.443 | 0.506 · 0.668 |
| **six-head CNN, SGD, MGDA-GN** | 0.491 · 0.554 | 0.519 · 0.420 | 0.479 · 0.716 |
| **six-head CNN, SGD, MGDA-LN** | 0.466 · 0.550 | 0.549 · 0.468 | 0.491 · 0.695 |
| **six-head CNN, SGD, MGDA-LGN** | 0.496 · 0.539 | 0.536 · 0.435 | 0.554 · 0.716 |
| **six-head CNN, SGD, SVD-PGA** | 0.476 · 0.550 | 0.512 · 0.411 | 0.494 · 0.714 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.473 · 0.546 | 0.517 · 0.431 | 0.508 · 0.731 |
| **six-head CNN, SGD, UPGrad** | 0.502 · 0.541 | 0.523 · 0.389 | 0.491 · 0.683 |
