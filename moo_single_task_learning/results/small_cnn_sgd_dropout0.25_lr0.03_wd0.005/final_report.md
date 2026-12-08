# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.842 [0.824, 0.859] | 0.897 [0.883, 0.909] | 0.949 [0.943, 0.954] | 0.700 · 0.733 | 0.870 · 0.943 | 0.934 · 0.987 | 0.885 · 0.917 | 0.820 · 0.957 |
| **six-head CNN, SGD, MGDA** | 0.839 [0.821, 0.856] | 0.909 [0.895, 0.922] | 0.953 [0.946, 0.961] | 0.615 · 0.678 | 0.840 · 0.894 | 0.945 · 0.984 | 0.855 · 0.935 | 0.940 · 0.997 |
| **six-head CNN, SGD, MGDA-GN** | 0.850 [0.834, 0.866] | 0.923 [0.909, 0.936] | 0.961 [0.954, 0.968] | 0.615 · 0.712 | 0.890 · 0.967 | 0.925 · 0.987 | 0.955 · 0.983 | 0.865 · 0.999 |
| **six-head CNN, SGD, MGDA-LN** | 0.829 [0.812, 0.846] | 0.846 [0.829, 0.867] | 0.921 [0.912, 0.931] | 0.475 · 0.587 | 0.930 · 0.984 | 0.970 · 0.996 | 0.915 · 0.931 | 0.855 · 0.871 |
| **six-head CNN, SGD, MGDA-LGN** | 0.862 [0.845, 0.879] | 0.930 [0.920, 0.940] | 0.959 [0.952, 0.966] | 0.655 · 0.671 | 0.940 · 0.990 | 0.985 · 0.998 | 0.860 · 0.982 | 0.870 · 0.962 |
| **six-head CNN, SGD, SVD-PGA** | 0.862 [0.846, 0.877] | 0.921 [0.907, 0.933] | 0.964 [0.958, 0.970] | 0.550 · 0.608 | 0.915 · 0.995 | 0.975 · 0.997 | 0.930 · 0.915 | 0.940 · 0.979 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.844 [0.827, 0.861] | 0.902 [0.887, 0.918] | 0.959 [0.953, 0.966] | 0.515 · 0.604 | 0.910 · 0.979 | 0.965 · 0.996 | 0.930 · 0.942 | 0.900 · 0.958 |
| **six-head CNN, SGD, UPGrad** | 0.868 [0.854, 0.882] | 0.887 [0.870, 0.905] | 0.944 [0.937, 0.951] | 0.715 · 0.684 | 0.905 · 0.929 | 0.935 · 0.987 | 0.940 · 0.933 | 0.845 · 0.914 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.615 [0.595, 0.634] | 0.476 [0.447, 0.509] | 0.653 [0.633, 0.671] | 0.666 · 0.542 | 0.676 · 0.607 | 0.528 · 0.484 | 0.556 · 0.217 | 0.663 · 0.432 |
| **six-head CNN, SGD, MGDA** | 0.606 [0.588, 0.623] | 0.459 [0.433, 0.491] | 0.644 [0.631, 0.657] | 0.628 · 0.540 | 0.642 · 0.641 | 0.500 · 0.422 | 0.511 · 0.219 | 0.700 · 0.415 |
| **six-head CNN, SGD, MGDA-GN** | 0.598 [0.585, 0.611] | 0.503 [0.482, 0.528] | 0.673 [0.659, 0.688] | 0.574 · 0.619 | 0.709 · 0.630 | 0.485 · 0.493 | 0.551 · 0.269 | 0.713 · 0.370 |
| **six-head CNN, SGD, MGDA-LN** | 0.637 [0.620, 0.651] | 0.480 [0.452, 0.517] | 0.689 [0.670, 0.706] | 0.671 · 0.540 | 0.717 · 0.549 | 0.500 · 0.530 | 0.521 · 0.342 | 0.678 · 0.452 |
| **six-head CNN, SGD, MGDA-LGN** | 0.594 [0.572, 0.618] | 0.479 [0.462, 0.499] | 0.641 [0.626, 0.657] | 0.597 · 0.505 | 0.654 · 0.634 | 0.563 · 0.501 | 0.554 · 0.190 | 0.596 · 0.407 |
| **six-head CNN, SGD, SVD-PGA** | 0.641 [0.621, 0.660] | 0.488 [0.462, 0.516] | 0.663 [0.643, 0.681] | 0.640 · 0.525 | 0.670 · 0.613 | 0.613 · 0.590 | 0.535 · 0.276 | 0.680 · 0.415 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.618 [0.600, 0.634] | 0.464 [0.442, 0.495] | 0.656 [0.641, 0.670] | 0.608 · 0.527 | 0.693 · 0.623 | 0.627 · 0.544 | 0.518 · 0.254 | 0.582 · 0.414 |
| **six-head CNN, SGD, UPGrad** | 0.611 [0.592, 0.630] | 0.509 [0.479, 0.542] | 0.670 [0.650, 0.689] | 0.614 · 0.612 | 0.701 · 0.638 | 0.512 · 0.436 | 0.532 · 0.293 | 0.699 · 0.449 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.523 · 0.415 | 0.447 · 0.543 | 0.489 · 0.118 |
| **six-head CNN, SGD, MGDA** | 0.483 · 0.364 | 0.530 · 0.546 | 0.512 · 0.124 |
| **six-head CNN, SGD, MGDA-GN** | 0.433 · 0.395 | 0.524 · 0.589 | 0.515 · 0.139 |
| **six-head CNN, SGD, MGDA-LN** | 0.590 · 0.511 | 0.480 · 0.506 | 0.508 · 0.117 |
| **six-head CNN, SGD, MGDA-LGN** | 0.450 · 0.359 | 0.481 · 0.575 | 0.466 · 0.107 |
| **six-head CNN, SGD, SVD-PGA** | 0.580 · 0.493 | 0.469 · 0.543 | 0.482 · 0.098 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.506 · 0.502 | 0.466 · 0.498 | 0.560 · 0.134 |
| **six-head CNN, SGD, UPGrad** | 0.502 · 0.496 | 0.446 · 0.567 | 0.524 · 0.183 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.668 [0.648, 0.686] | 0.445 [0.415, 0.478] | 0.727 [0.710, 0.743] | 0.748 · 0.522 | 0.690 · 0.540 | 0.542 · 0.481 | 0.639 · 0.214 | 0.728 · 0.425 |
| **six-head CNN, SGD, MGDA** | 0.646 [0.628, 0.662] | 0.430 [0.406, 0.465] | 0.706 [0.693, 0.717] | 0.733 · 0.532 | 0.648 · 0.580 | 0.500 · 0.408 | 0.527 · 0.188 | 0.781 · 0.412 |
| **six-head CNN, SGD, MGDA-GN** | 0.653 [0.640, 0.664] | 0.489 [0.469, 0.513] | 0.752 [0.740, 0.764] | 0.619 · 0.613 | 0.773 · 0.619 | 0.496 · 0.484 | 0.614 · 0.262 | 0.798 · 0.370 |
| **six-head CNN, SGD, MGDA-LN** | 0.675 [0.659, 0.689] | 0.436 [0.410, 0.474] | 0.737 [0.720, 0.754] | 0.752 · 0.516 | 0.784 · 0.537 | 0.500 · 0.403 | 0.562 · 0.332 | 0.694 · 0.383 |
| **six-head CNN, SGD, MGDA-LGN** | 0.630 [0.610, 0.652] | 0.419 [0.402, 0.439] | 0.673 [0.659, 0.686] | 0.539 · 0.358 | 0.689 · 0.600 | 0.594 · 0.492 | 0.642 · 0.179 | 0.668 · 0.399 |
| **six-head CNN, SGD, SVD-PGA** | 0.673 [0.653, 0.693] | 0.443 [0.414, 0.474] | 0.702 [0.683, 0.720] | 0.713 · 0.503 | 0.707 · 0.554 | 0.633 · 0.566 | 0.574 · 0.260 | 0.682 · 0.388 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.690 [0.675, 0.706] | 0.446 [0.426, 0.477] | 0.725 [0.714, 0.737] | 0.717 · 0.516 | 0.783 · 0.607 | 0.654 · 0.523 | 0.606 · 0.238 | 0.636 · 0.406 |
| **six-head CNN, SGD, UPGrad** | 0.665 [0.646, 0.684] | 0.480 [0.451, 0.514] | 0.733 [0.716, 0.749] | 0.723 · 0.610 | 0.739 · 0.595 | 0.555 · 0.434 | 0.546 · 0.237 | 0.770 · 0.442 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.523 · 0.415 | 0.454 · 0.004 | 0.447 · 0.543 | 0.489 · 0.118 |
| **six-head CNN, SGD, MGDA** | 0.483 · 0.364 | 0.438 · 0.004 | 0.530 · 0.546 | 0.512 · 0.124 |
| **six-head CNN, SGD, MGDA-GN** | 0.433 · 0.395 | 0.484 · 0.006 | 0.524 · 0.589 | 0.515 · 0.139 |
| **six-head CNN, SGD, MGDA-LN** | 0.590 · 0.511 | 0.448 · 0.017 | 0.480 · 0.506 | 0.508 · 0.117 |
| **six-head CNN, SGD, MGDA-LGN** | 0.450 · 0.359 | 0.369 · 0.004 | 0.481 · 0.575 | 0.466 · 0.107 |
| **six-head CNN, SGD, SVD-PGA** | 0.580 · 0.493 | 0.408 · 0.004 | 0.469 · 0.543 | 0.482 · 0.098 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.506 · 0.502 | 0.484 · 0.005 | 0.466 · 0.498 | 0.560 · 0.134 |
| **six-head CNN, SGD, UPGrad** | 0.502 · 0.496 | 0.420 · 0.005 | 0.446 · 0.567 | 0.524 · 0.183 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.674 [0.659, 0.689] | 0.827 [0.817, 0.838] | 0.735 [0.721, 0.749] | 0.623 · 0.845 | 0.700 · 0.841 | 0.680 · 0.893 | 0.648 · 0.780 | 0.688 · 0.862 |
| **six-head CNN, SGD, MGDA** | 0.661 [0.646, 0.677] | 0.810 [0.800, 0.821] | 0.725 [0.712, 0.737] | 0.655 · 0.835 | 0.636 · 0.846 | 0.704 · 0.884 | 0.648 · 0.778 | 0.683 · 0.862 |
| **six-head CNN, SGD, MGDA-GN** | 0.673 [0.662, 0.683] | 0.825 [0.815, 0.838] | 0.731 [0.719, 0.743] | 0.649 · 0.812 | 0.684 · 0.861 | 0.656 · 0.832 | 0.646 · 0.805 | 0.740 · 0.849 |
| **six-head CNN, SGD, MGDA-LN** | 0.706 [0.692, 0.718] | 0.845 [0.836, 0.854] | 0.750 [0.738, 0.761] | 0.617 · 0.852 | 0.687 · 0.847 | 0.768 · 0.910 | 0.690 · 0.812 | 0.714 · 0.870 |
| **six-head CNN, SGD, MGDA-LGN** | 0.659 [0.642, 0.677] | 0.800 [0.785, 0.816] | 0.716 [0.700, 0.732] | 0.607 · 0.791 | 0.675 · 0.847 | 0.671 · 0.866 | 0.667 · 0.777 | 0.670 · 0.847 |
| **six-head CNN, SGD, SVD-PGA** | 0.668 [0.653, 0.682] | 0.824 [0.815, 0.834] | 0.723 [0.711, 0.735] | 0.642 · 0.866 | 0.679 · 0.833 | 0.764 · 0.883 | 0.675 · 0.805 | 0.650 · 0.873 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.670 [0.656, 0.683] | 0.833 [0.822, 0.844] | 0.728 [0.716, 0.741] | 0.614 · 0.832 | 0.683 · 0.817 | 0.769 · 0.910 | 0.648 · 0.817 | 0.656 · 0.876 |
| **six-head CNN, SGD, UPGrad** | 0.668 [0.654, 0.681] | 0.842 [0.832, 0.851] | 0.748 [0.736, 0.759] | 0.641 · 0.831 | 0.682 · 0.842 | 0.705 · 0.904 | 0.658 · 0.786 | 0.666 · 0.861 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.517 · 0.525 | 0.603 · 0.947 | 0.527 · 0.407 | 0.487 · 0.674 |
| **six-head CNN, SGD, MGDA** | 0.475 · 0.529 | 0.547 · 0.964 | 0.506 · 0.416 | 0.476 · 0.676 |
| **six-head CNN, SGD, MGDA-GN** | 0.495 · 0.574 | 0.494 · 0.950 | 0.509 · 0.363 | 0.441 · 0.651 |
| **six-head CNN, SGD, MGDA-LN** | 0.542 · 0.626 | 0.541 · 0.969 | 0.520 · 0.350 | 0.561 · 0.697 |
| **six-head CNN, SGD, MGDA-LGN** | 0.521 · 0.542 | 0.529 · 0.932 | 0.524 · 0.403 | 0.455 · 0.698 |
| **six-head CNN, SGD, SVD-PGA** | 0.478 · 0.518 | 0.537 · 0.949 | 0.512 · 0.340 | 0.487 · 0.643 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.474 · 0.511 | 0.545 · 0.978 | 0.540 · 0.433 | 0.510 · 0.690 |
| **six-head CNN, SGD, UPGrad** | 0.455 · 0.553 | 0.535 · 0.968 | 0.516 · 0.387 | 0.469 · 0.676 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.598 [0.579, 0.616] | 0.622 [0.601, 0.648] | 0.623 [0.604, 0.642] | 0.571 · 0.681 | 0.608 · 0.645 | 0.632 · 0.741 | 0.504 · 0.535 | 0.628 · 0.582 |
| **six-head CNN, SGD, MGDA** | 0.567 [0.549, 0.586] | 0.615 [0.598, 0.636] | 0.630 [0.613, 0.646] | 0.581 · 0.709 | 0.564 · 0.596 | 0.569 · 0.738 | 0.504 · 0.529 | 0.654 · 0.649 |
| **six-head CNN, SGD, MGDA-GN** | 0.562 [0.550, 0.574] | 0.616 [0.597, 0.639] | 0.621 [0.603, 0.637] | 0.568 · 0.721 | 0.578 · 0.603 | 0.496 · 0.625 | 0.543 · 0.517 | 0.638 · 0.591 |
| **six-head CNN, SGD, MGDA-LN** | 0.625 [0.610, 0.640] | 0.646 [0.628, 0.670] | 0.643 [0.627, 0.659] | 0.589 · 0.717 | 0.578 · 0.674 | 0.680 · 0.784 | 0.577 · 0.581 | 0.627 · 0.571 |
| **six-head CNN, SGD, MGDA-LGN** | 0.577 [0.558, 0.597] | 0.627 [0.605, 0.654] | 0.623 [0.604, 0.641] | 0.566 · 0.698 | 0.591 · 0.677 | 0.529 · 0.749 | 0.562 · 0.588 | 0.632 · 0.645 |
| **six-head CNN, SGD, SVD-PGA** | 0.578 [0.562, 0.594] | 0.597 [0.580, 0.621] | 0.604 [0.589, 0.619] | 0.529 · 0.720 | 0.590 · 0.593 | 0.686 · 0.775 | 0.568 · 0.556 | 0.627 · 0.584 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.585 [0.569, 0.602] | 0.617 [0.597, 0.641] | 0.616 [0.599, 0.633] | 0.540 · 0.672 | 0.578 · 0.617 | 0.690 · 0.785 | 0.526 · 0.569 | 0.633 · 0.623 |
| **six-head CNN, SGD, UPGrad** | 0.564 [0.548, 0.581] | 0.634 [0.615, 0.660] | 0.639 [0.624, 0.654] | 0.560 · 0.714 | 0.586 · 0.670 | 0.555 · 0.770 | 0.541 · 0.527 | 0.598 · 0.650 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.517 · 0.525 | 0.527 · 0.407 | 0.487 · 0.674 |
| **six-head CNN, SGD, MGDA** | 0.475 · 0.529 | 0.506 · 0.416 | 0.476 · 0.676 |
| **six-head CNN, SGD, MGDA-GN** | 0.495 · 0.574 | 0.509 · 0.363 | 0.441 · 0.651 |
| **six-head CNN, SGD, MGDA-LN** | 0.542 · 0.626 | 0.520 · 0.350 | 0.561 · 0.697 |
| **six-head CNN, SGD, MGDA-LGN** | 0.521 · 0.542 | 0.524 · 0.403 | 0.455 · 0.698 |
| **six-head CNN, SGD, SVD-PGA** | 0.478 · 0.518 | 0.512 · 0.340 | 0.487 · 0.643 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.474 · 0.511 | 0.540 · 0.433 | 0.510 · 0.690 |
| **six-head CNN, SGD, UPGrad** | 0.455 · 0.553 | 0.516 · 0.387 | 0.469 · 0.676 |
