# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 2, 3; seeds 0–4 on folds 1, 4, 5
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.865 [0.849, 0.880] | 0.920 [0.907, 0.933] | 0.962 [0.956, 0.967] | 0.620 · 0.697 | 0.955 · 0.987 | 0.980 · 0.997 | 0.880 · 0.909 | 0.890 · 0.969 |
| **six-head CNN, SGD, MGDA** | 0.855 [0.839, 0.871] | 0.872 [0.860, 0.886] | 0.937 [0.931, 0.943] | 0.620 · 0.626 | 0.890 · 0.957 | 0.965 · 0.995 | 0.865 · 0.931 | 0.935 · 0.997 |
| **six-head CNN, SGD, MGDA-GN** | 0.775 [0.758, 0.791] | 0.891 [0.881, 0.902] | 0.941 [0.934, 0.948] | 0.420 · 0.577 | 0.895 · 0.967 | 0.975 · 1.000 | 0.740 · 0.932 | 0.845 · 0.995 |
| **six-head CNN, SGD, MGDA-LN** | 0.877 [0.863, 0.891] | 0.939 [0.930, 0.948] | 0.970 [0.965, 0.975] | 0.675 · 0.743 | 0.950 · 0.977 | 0.990 · 0.998 | 0.855 · 0.936 | 0.915 · 0.994 |
| **six-head CNN, SGD, MGDA-LGN** | 0.828 [0.812, 0.844] | 0.912 [0.900, 0.924] | 0.957 [0.950, 0.963] | 0.475 · 0.541 | 0.915 · 0.990 | 1.000 · 1.000 | 0.865 · 0.905 | 0.885 · 0.933 |
| **six-head CNN, SGD, SVD-PGA** | 0.833 [0.818, 0.849] | 0.918 [0.905, 0.931] | 0.962 [0.955, 0.968] | 0.635 · 0.727 | 0.920 · 0.974 | 0.990 · 1.000 | 0.700 · 0.833 | 0.920 · 0.980 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.890 [0.876, 0.904] | 0.936 [0.926, 0.944] | 0.968 [0.962, 0.972] | 0.635 · 0.621 | 0.980 · 0.996 | 0.990 · 0.993 | 0.920 · 0.950 | 0.925 · 1.000 |
| **six-head CNN, SGD, UPGrad** | 0.896 [0.883, 0.908] | 0.949 [0.939, 0.959] | 0.979 [0.975, 0.982] | 0.595 · 0.675 | 0.970 · 0.994 | 0.995 · 1.000 | 0.965 · 0.986 | 0.955 · 0.984 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.624 [0.608, 0.640] | 0.483 [0.462, 0.511] | 0.672 [0.656, 0.687] | 0.666 · 0.555 | 0.624 · 0.638 | 0.611 · 0.577 | 0.519 · 0.209 | 0.668 · 0.341 |
| **six-head CNN, SGD, MGDA** | 0.564 [0.544, 0.585] | 0.439 [0.418, 0.470] | 0.624 [0.605, 0.641] | 0.374 · 0.351 | 0.701 · 0.650 | 0.553 · 0.555 | 0.582 · 0.232 | 0.682 · 0.440 |
| **six-head CNN, SGD, MGDA-GN** | 0.674 [0.657, 0.691] | 0.491 [0.472, 0.517] | 0.685 [0.669, 0.700] | 0.676 · 0.546 | 0.709 · 0.599 | 0.656 · 0.521 | 0.506 · 0.256 | 0.704 · 0.371 |
| **six-head CNN, SGD, MGDA-LN** | 0.621 [0.609, 0.634] | 0.493 [0.477, 0.517] | 0.690 [0.679, 0.701] | 0.643 · 0.545 | 0.701 · 0.637 | 0.505 · 0.580 | 0.565 · 0.307 | 0.708 · 0.385 |
| **six-head CNN, SGD, MGDA-LGN** | 0.586 [0.568, 0.603] | 0.456 [0.436, 0.484] | 0.623 [0.607, 0.638] | 0.521 · 0.455 | 0.686 · 0.609 | 0.489 · 0.265 | 0.549 · 0.205 | 0.639 · 0.409 |
| **six-head CNN, SGD, SVD-PGA** | 0.598 [0.584, 0.611] | 0.506 [0.486, 0.528] | 0.676 [0.661, 0.690] | 0.527 · 0.552 | 0.693 · 0.646 | 0.537 · 0.447 | 0.542 · 0.267 | 0.653 · 0.427 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.631 [0.621, 0.641] | 0.510 [0.487, 0.539] | 0.698 [0.687, 0.709] | 0.672 · 0.561 | 0.709 · 0.614 | 0.526 · 0.534 | 0.544 · 0.278 | 0.700 · 0.440 |
| **six-head CNN, SGD, UPGrad** | 0.606 [0.588, 0.622] | 0.478 [0.454, 0.512] | 0.668 [0.650, 0.683] | 0.609 · 0.529 | 0.701 · 0.580 | 0.500 · 0.433 | 0.486 · 0.283 | 0.688 · 0.429 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.538 · 0.454 | 0.470 · 0.525 | 0.508 · 0.104 |
| **six-head CNN, SGD, MGDA** | 0.463 · 0.451 | 0.479 · 0.539 | 0.514 · 0.124 |
| **six-head CNN, SGD, MGDA-GN** | 0.595 · 0.455 | 0.466 · 0.542 | 0.547 · 0.169 |
| **six-head CNN, SGD, MGDA-LN** | 0.509 · 0.455 | 0.466 · 0.540 | 0.484 · 0.081 |
| **six-head CNN, SGD, MGDA-LGN** | 0.454 · 0.474 | 0.543 · 0.514 | 0.490 · 0.116 |
| **six-head CNN, SGD, SVD-PGA** | 0.506 · 0.511 | 0.435 · 0.561 | 0.548 · 0.150 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.514 · 0.576 | 0.447 · 0.543 | 0.493 · 0.146 |
| **six-head CNN, SGD, UPGrad** | 0.556 · 0.468 | 0.422 · 0.522 | 0.489 · 0.117 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.673 [0.657, 0.690] | 0.443 [0.421, 0.476] | 0.742 [0.727, 0.756] | 0.754 · 0.544 | 0.665 · 0.613 | 0.599 · 0.418 | 0.565 · 0.201 | 0.749 · 0.339 |
| **six-head CNN, SGD, MGDA** | 0.623 [0.604, 0.642] | 0.404 [0.382, 0.437] | 0.696 [0.678, 0.713] | 0.414 · 0.308 | 0.791 · 0.641 | 0.570 · 0.491 | 0.647 · 0.219 | 0.762 · 0.436 |
| **six-head CNN, SGD, MGDA-GN** | 0.747 [0.732, 0.763] | 0.483 [0.464, 0.508] | 0.769 [0.757, 0.781] | 0.764 · 0.537 | 0.799 · 0.592 | 0.720 · 0.514 | 0.556 · 0.247 | 0.791 · 0.367 |
| **six-head CNN, SGD, MGDA-LN** | 0.689 [0.678, 0.700] | 0.470 [0.453, 0.493] | 0.749 [0.740, 0.758] | 0.721 · 0.521 | 0.791 · 0.623 | 0.512 · 0.428 | 0.645 · 0.305 | 0.795 · 0.381 |
| **six-head CNN, SGD, MGDA-LGN** | 0.624 [0.606, 0.640] | 0.424 [0.403, 0.453] | 0.698 [0.682, 0.713] | 0.554 · 0.412 | 0.744 · 0.596 | 0.493 · 0.240 | 0.592 · 0.195 | 0.696 · 0.408 |
| **six-head CNN, SGD, SVD-PGA** | 0.676 [0.663, 0.689] | 0.491 [0.471, 0.513] | 0.753 [0.741, 0.765] | 0.631 · 0.541 | 0.779 · 0.642 | 0.583 · 0.440 | 0.633 · 0.253 | 0.724 · 0.415 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.711 [0.702, 0.720] | 0.498 [0.478, 0.526] | 0.773 [0.764, 0.782] | 0.765 · 0.557 | 0.799 · 0.603 | 0.576 · 0.530 | 0.630 · 0.273 | 0.781 · 0.435 |
| **six-head CNN, SGD, UPGrad** | 0.666 [0.650, 0.681] | 0.471 [0.447, 0.504] | 0.760 [0.748, 0.771] | 0.687 · 0.523 | 0.791 · 0.577 | 0.500 · 0.431 | 0.542 · 0.269 | 0.770 · 0.426 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.538 · 0.454 | 0.472 · 0.011 | 0.470 · 0.525 | 0.508 · 0.104 |
| **six-head CNN, SGD, MGDA** | 0.463 · 0.451 | 0.484 · 0.006 | 0.479 · 0.539 | 0.514 · 0.124 |
| **six-head CNN, SGD, MGDA-GN** | 0.595 · 0.455 | 0.498 · 0.009 | 0.466 · 0.542 | 0.547 · 0.169 |
| **six-head CNN, SGD, MGDA-LN** | 0.509 · 0.455 | 0.484 · 0.017 | 0.466 · 0.540 | 0.484 · 0.081 |
| **six-head CNN, SGD, MGDA-LGN** | 0.454 · 0.474 | 0.456 · 0.006 | 0.543 · 0.514 | 0.490 · 0.116 |
| **six-head CNN, SGD, SVD-PGA** | 0.506 · 0.511 | 0.462 · 0.006 | 0.435 · 0.561 | 0.548 · 0.150 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.514 · 0.576 | 0.498 · 0.005 | 0.447 · 0.543 | 0.493 · 0.146 |
| **six-head CNN, SGD, UPGrad** | 0.556 · 0.468 | 0.498 · 0.004 | 0.422 · 0.522 | 0.489 · 0.117 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.686 [0.671, 0.701] | 0.831 [0.822, 0.841] | 0.731 [0.718, 0.743] | 0.651 · 0.860 | 0.669 · 0.864 | 0.765 · 0.909 | 0.669 · 0.771 | 0.699 · 0.852 |
| **six-head CNN, SGD, MGDA** | 0.693 [0.679, 0.707] | 0.824 [0.813, 0.837] | 0.740 [0.728, 0.752] | 0.620 · 0.801 | 0.672 · 0.857 | 0.761 · 0.905 | 0.675 · 0.771 | 0.718 · 0.878 |
| **six-head CNN, SGD, MGDA-GN** | 0.667 [0.651, 0.684] | 0.828 [0.819, 0.838] | 0.735 [0.722, 0.748] | 0.602 · 0.842 | 0.650 · 0.858 | 0.691 · 0.844 | 0.673 · 0.782 | 0.713 · 0.876 |
| **six-head CNN, SGD, MGDA-LN** | 0.666 [0.650, 0.682] | 0.818 [0.807, 0.831] | 0.734 [0.719, 0.749] | 0.650 · 0.807 | 0.687 · 0.860 | 0.689 · 0.893 | 0.656 · 0.774 | 0.634 · 0.760 |
| **six-head CNN, SGD, MGDA-LGN** | 0.690 [0.676, 0.704] | 0.834 [0.823, 0.847] | 0.749 [0.736, 0.762] | 0.565 · 0.839 | 0.683 · 0.848 | 0.745 · 0.907 | 0.665 · 0.778 | 0.735 · 0.867 |
| **six-head CNN, SGD, SVD-PGA** | 0.658 [0.643, 0.673] | 0.830 [0.822, 0.839] | 0.719 [0.707, 0.730] | 0.651 · 0.822 | 0.682 · 0.858 | 0.684 · 0.890 | 0.671 · 0.791 | 0.636 · 0.837 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.688 [0.674, 0.703] | 0.846 [0.839, 0.854] | 0.754 [0.743, 0.765] | 0.652 · 0.820 | 0.676 · 0.863 | 0.762 · 0.896 | 0.667 · 0.779 | 0.701 · 0.884 |
| **six-head CNN, SGD, UPGrad** | 0.709 [0.696, 0.721] | 0.860 [0.855, 0.865] | 0.769 [0.761, 0.777] | 0.679 · 0.848 | 0.684 · 0.869 | 0.780 · 0.912 | 0.679 · 0.783 | 0.716 · 0.881 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.487 · 0.524 | 0.547 · 0.962 | 0.505 · 0.338 | 0.526 · 0.672 |
| **six-head CNN, SGD, MGDA** | 0.495 · 0.533 | 0.543 · 0.943 | 0.565 · 0.442 | 0.514 · 0.706 |
| **six-head CNN, SGD, MGDA-GN** | 0.482 · 0.519 | 0.494 · 0.935 | 0.562 · 0.460 | 0.466 · 0.671 |
| **six-head CNN, SGD, MGDA-LN** | 0.525 · 0.559 | 0.559 · 0.938 | 0.540 · 0.421 | 0.439 · 0.683 |
| **six-head CNN, SGD, MGDA-LGN** | 0.545 · 0.555 | 0.541 · 0.950 | 0.565 · 0.482 | 0.490 · 0.721 |
| **six-head CNN, SGD, SVD-PGA** | 0.492 · 0.537 | 0.595 · 0.965 | 0.481 · 0.343 | 0.443 · 0.640 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.481 · 0.547 | 0.543 · 0.957 | 0.521 · 0.421 | 0.513 · 0.711 |
| **six-head CNN, SGD, UPGrad** | 0.529 · 0.557 | 0.498 · 0.964 | 0.517 · 0.431 | 0.524 · 0.719 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.581 [0.562, 0.599] | 0.609 [0.591, 0.634] | 0.614 [0.596, 0.631] | 0.543 · 0.720 | 0.597 · 0.621 | 0.679 · 0.750 | 0.508 · 0.527 | 0.618 · 0.590 |
| **six-head CNN, SGD, MGDA** | 0.609 [0.591, 0.626] | 0.639 [0.624, 0.660] | 0.628 [0.613, 0.643] | 0.565 · 0.706 | 0.578 · 0.634 | 0.678 · 0.749 | 0.553 · 0.538 | 0.646 · 0.647 |
| **six-head CNN, SGD, MGDA-GN** | 0.546 [0.525, 0.566] | 0.610 [0.590, 0.635] | 0.612 [0.593, 0.630] | 0.518 · 0.685 | 0.506 · 0.597 | 0.540 · 0.684 | 0.514 · 0.552 | 0.651 · 0.590 |
| **six-head CNN, SGD, MGDA-LN** | 0.589 [0.571, 0.609] | 0.629 [0.607, 0.657] | 0.646 [0.626, 0.666] | 0.598 · 0.670 | 0.584 · 0.667 | 0.550 · 0.722 | 0.549 · 0.555 | 0.664 · 0.657 |
| **six-head CNN, SGD, MGDA-LGN** | 0.624 [0.608, 0.641] | 0.659 [0.641, 0.684] | 0.648 [0.630, 0.665] | 0.554 · 0.709 | 0.596 · 0.679 | 0.654 · 0.763 | 0.563 · 0.551 | 0.676 · 0.605 |
| **six-head CNN, SGD, SVD-PGA** | 0.551 [0.533, 0.568] | 0.591 [0.572, 0.614] | 0.589 [0.572, 0.604] | 0.561 · 0.695 | 0.600 · 0.616 | 0.533 · 0.694 | 0.562 · 0.526 | 0.538 · 0.503 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.596 [0.579, 0.612] | 0.652 [0.634, 0.674] | 0.645 [0.630, 0.660] | 0.576 · 0.717 | 0.584 · 0.674 | 0.658 · 0.773 | 0.547 · 0.560 | 0.638 · 0.651 |
| **six-head CNN, SGD, UPGrad** | 0.628 [0.613, 0.643] | 0.662 [0.647, 0.680] | 0.659 [0.646, 0.672] | 0.633 · 0.726 | 0.578 · 0.634 | 0.704 · 0.770 | 0.568 · 0.549 | 0.648 · 0.650 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.487 · 0.524 | 0.505 · 0.338 | 0.526 · 0.672 |
| **six-head CNN, SGD, MGDA** | 0.495 · 0.533 | 0.565 · 0.442 | 0.514 · 0.706 |
| **six-head CNN, SGD, MGDA-GN** | 0.482 · 0.519 | 0.562 · 0.460 | 0.466 · 0.671 |
| **six-head CNN, SGD, MGDA-LN** | 0.525 · 0.559 | 0.540 · 0.421 | 0.439 · 0.683 |
| **six-head CNN, SGD, MGDA-LGN** | 0.545 · 0.555 | 0.565 · 0.482 | 0.490 · 0.721 |
| **six-head CNN, SGD, SVD-PGA** | 0.492 · 0.537 | 0.481 · 0.343 | 0.443 · 0.640 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.481 · 0.547 | 0.521 · 0.421 | 0.513 · 0.711 |
| **six-head CNN, SGD, UPGrad** | 0.529 · 0.557 | 0.517 · 0.431 | 0.524 · 0.719 |
