# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_wd0.1`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.907 [0.893, 0.921] | 0.948 [0.938, 0.957] | 0.977 [0.972, 0.981] | 0.720 · 0.704 | 0.955 · 0.996 | 0.990 · 1.000 | 0.945 · 0.986 | 0.925 · 0.999 |
| **six-head CNN, AdamW, MGDA** | 0.862 [0.843, 0.879] | 0.911 [0.896, 0.926] | 0.961 [0.953, 0.968] | 0.655 · 0.639 | 0.935 · 0.964 | 0.975 · 0.996 | 0.865 · 0.970 | 0.880 · 0.969 |
| **six-head CNN, AdamW, MGDA-GN** | 0.833 [0.815, 0.851] | 0.885 [0.870, 0.900] | 0.943 [0.934, 0.952] | 0.515 · 0.592 | 0.965 · 0.992 | 0.970 · 0.981 | 0.905 · 0.981 | 0.810 · 0.945 |
| **six-head CNN, AdamW, MGDA-LN** | 0.830 [0.814, 0.845] | 0.913 [0.902, 0.924] | 0.956 [0.951, 0.962] | 0.535 · 0.585 | 0.945 · 0.989 | 0.939 · 0.984 | 0.985 · 0.999 | 0.745 · 0.917 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.842 [0.826, 0.858] | 0.929 [0.914, 0.941] | 0.964 [0.957, 0.971] | 0.600 · 0.720 | 0.940 · 0.993 | 0.950 · 0.994 | 0.965 · 0.978 | 0.755 · 0.837 |
| **six-head CNN, AdamW, SVD-PGA** | 0.730 [0.717, 0.742] | 0.803 [0.792, 0.816] | 0.884 [0.876, 0.892] | 0.475 · 0.426 | 0.920 · 0.998 | 0.935 · 0.990 | 0.985 · 0.997 | 0.335 · 0.507 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.732 [0.716, 0.748] | 0.817 [0.799, 0.835] | 0.897 [0.887, 0.908] | 0.680 · 0.773 | 0.815 · 0.904 | 0.965 · 0.994 | 0.750 · 0.872 | 0.450 · 0.649 |
| **six-head CNN, AdamW, UPGrad** | 0.900 [0.888, 0.912] | 0.954 [0.948, 0.960] | 0.972 [0.969, 0.976] | 0.610 · 0.721 | 0.995 · 1.000 | 0.990 · 1.000 | 0.925 · 0.995 | 0.980 · 0.998 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.616 [0.600, 0.630] | 0.464 [0.439, 0.498] | 0.656 [0.641, 0.670] | 0.615 · 0.537 | 0.701 · 0.619 | 0.559 · 0.606 | 0.529 · 0.232 | 0.698 · 0.430 |
| **six-head CNN, AdamW, MGDA** | 0.572 [0.558, 0.586] | 0.461 [0.440, 0.492] | 0.643 [0.628, 0.658] | 0.657 · 0.556 | 0.624 · 0.599 | 0.507 · 0.439 | 0.516 · 0.245 | 0.659 · 0.547 |
| **six-head CNN, AdamW, MGDA-GN** | 0.618 [0.600, 0.636] | 0.490 [0.466, 0.520] | 0.670 [0.653, 0.686] | 0.501 · 0.573 | 0.695 · 0.576 | 0.571 · 0.512 | 0.534 · 0.221 | 0.697 · 0.464 |
| **six-head CNN, AdamW, MGDA-LN** | 0.598 [0.576, 0.622] | 0.438 [0.422, 0.463] | 0.640 [0.621, 0.660] | 0.540 · 0.493 | 0.687 · 0.629 | 0.584 · 0.506 | 0.537 · 0.224 | 0.664 · 0.432 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.642 [0.626, 0.659] | 0.450 [0.427, 0.480] | 0.647 [0.629, 0.665] | 0.570 · 0.551 | 0.691 · 0.616 | 0.691 · 0.417 | 0.532 · 0.207 | 0.688 · 0.479 |
| **six-head CNN, AdamW, SVD-PGA** | 0.613 [0.604, 0.622] | 0.467 [0.449, 0.489] | 0.651 [0.639, 0.663] | 0.534 · 0.518 | 0.707 · 0.665 | 0.489 · 0.442 | 0.511 · 0.250 | 0.713 · 0.458 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.662 [0.640, 0.683] | 0.510 [0.484, 0.542] | 0.703 [0.683, 0.721] | 0.644 · 0.532 | 0.707 · 0.641 | 0.689 · 0.572 | 0.501 · 0.204 | 0.663 · 0.436 |
| **six-head CNN, AdamW, UPGrad** | 0.606 [0.592, 0.619] | 0.513 [0.490, 0.538] | 0.681 [0.667, 0.693] | 0.515 · 0.556 | 0.709 · 0.648 | 0.543 · 0.500 | 0.529 · 0.239 | 0.703 · 0.472 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.513 · 0.520 | 0.444 · 0.485 | 0.473 · 0.120 |
| **six-head CNN, AdamW, MGDA** | 0.463 · 0.515 | 0.426 · 0.491 | 0.503 · 0.115 |
| **six-head CNN, AdamW, MGDA-GN** | 0.509 · 0.405 | 0.494 · 0.558 | 0.539 · 0.144 |
| **six-head CNN, AdamW, MGDA-LN** | 0.465 · 0.431 | 0.450 · 0.470 | 0.472 · 0.097 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.503 · 0.442 | 0.475 · 0.480 | 0.521 · 0.129 |
| **six-head CNN, AdamW, SVD-PGA** | 0.596 · 0.537 | 0.427 · 0.525 | 0.571 · 0.115 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.498 · 0.500 | 0.579 · 0.550 | 0.520 · 0.129 |
| **six-head CNN, AdamW, UPGrad** | 0.534 · 0.562 | 0.427 · 0.570 | 0.548 · 0.134 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.691 [0.677, 0.705] | 0.445 [0.419, 0.479] | 0.731 [0.719, 0.744] | 0.718 · 0.522 | 0.791 · 0.614 | 0.565 · 0.595 | 0.625 · 0.217 | 0.777 · 0.426 |
| **six-head CNN, AdamW, MGDA** | 0.639 [0.626, 0.651] | 0.444 [0.421, 0.475] | 0.727 [0.714, 0.739] | 0.758 · 0.542 | 0.653 · 0.578 | 0.510 · 0.428 | 0.598 · 0.231 | 0.758 · 0.545 |
| **six-head CNN, AdamW, MGDA-GN** | 0.707 [0.689, 0.724] | 0.476 [0.453, 0.507] | 0.745 [0.731, 0.759] | 0.678 · 0.573 | 0.784 · 0.564 | 0.629 · 0.506 | 0.602 · 0.206 | 0.770 · 0.457 |
| **six-head CNN, AdamW, MGDA-LN** | 0.659 [0.637, 0.682] | 0.415 [0.399, 0.441] | 0.712 [0.695, 0.729] | 0.643 · 0.467 | 0.763 · 0.614 | 0.625 · 0.471 | 0.630 · 0.209 | 0.653 · 0.407 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.728 [0.710, 0.743] | 0.438 [0.415, 0.467] | 0.738 [0.723, 0.752] | 0.687 · 0.540 | 0.768 · 0.606 | 0.763 · 0.414 | 0.618 · 0.192 | 0.764 · 0.472 |
| **six-head CNN, AdamW, SVD-PGA** | 0.672 [0.662, 0.681] | 0.442 [0.423, 0.465] | 0.718 [0.706, 0.731] | 0.672 · 0.505 | 0.747 · 0.632 | 0.493 · 0.392 | 0.559 · 0.220 | 0.798 · 0.456 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.733 [0.714, 0.751] | 0.494 [0.469, 0.527] | 0.763 [0.747, 0.780] | 0.756 · 0.526 | 0.784 · 0.632 | 0.718 · 0.516 | 0.560 · 0.185 | 0.749 · 0.434 |
| **six-head CNN, AdamW, UPGrad** | 0.642 [0.628, 0.656] | 0.437 [0.414, 0.463] | 0.706 [0.694, 0.717] | 0.609 · 0.546 | 0.758 · 0.632 | 0.578 · 0.494 | 0.625 · 0.234 | 0.622 · 0.216 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.513 · 0.520 | 0.492 · 0.004 | 0.444 · 0.485 | 0.473 · 0.120 |
| **six-head CNN, AdamW, MGDA** | 0.463 · 0.515 | 0.484 · 0.006 | 0.426 · 0.491 | 0.503 · 0.115 |
| **six-head CNN, AdamW, MGDA-GN** | 0.509 · 0.405 | 0.490 · 0.004 | 0.494 · 0.558 | 0.539 · 0.144 |
| **six-head CNN, AdamW, MGDA-LN** | 0.465 · 0.431 | 0.430 · 0.008 | 0.450 · 0.470 | 0.472 · 0.097 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.503 · 0.442 | 0.470 · 0.004 | 0.475 · 0.480 | 0.521 · 0.129 |
| **six-head CNN, AdamW, SVD-PGA** | 0.596 · 0.537 | 0.456 · 0.008 | 0.427 · 0.525 | 0.571 · 0.115 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.498 · 0.500 | 0.482 · 0.023 | 0.579 · 0.550 | 0.520 · 0.129 |
| **six-head CNN, AdamW, UPGrad** | 0.534 · 0.562 | 0.339 · 0.004 | 0.427 · 0.570 | 0.548 · 0.134 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.695 [0.681, 0.711] | 0.856 [0.849, 0.863] | 0.765 [0.755, 0.774] | 0.669 · 0.881 | 0.666 · 0.871 | 0.755 · 0.908 | 0.673 · 0.784 | 0.720 · 0.881 |
| **six-head CNN, AdamW, MGDA** | 0.679 [0.663, 0.695] | 0.830 [0.820, 0.841] | 0.742 [0.728, 0.754] | 0.620 · 0.835 | 0.661 · 0.824 | 0.784 · 0.911 | 0.673 · 0.801 | 0.677 · 0.818 |
| **six-head CNN, AdamW, MGDA-GN** | 0.685 [0.670, 0.700] | 0.836 [0.826, 0.847] | 0.745 [0.732, 0.758] | 0.607 · 0.838 | 0.688 · 0.846 | 0.746 · 0.890 | 0.683 · 0.806 | 0.715 · 0.867 |
| **six-head CNN, AdamW, MGDA-LN** | 0.668 [0.653, 0.684] | 0.829 [0.820, 0.839] | 0.725 [0.713, 0.736] | 0.676 · 0.888 | 0.629 · 0.801 | 0.767 · 0.907 | 0.662 · 0.803 | 0.678 · 0.871 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.693 [0.680, 0.704] | 0.830 [0.819, 0.842] | 0.750 [0.739, 0.763] | 0.666 · 0.852 | 0.680 · 0.849 | 0.760 · 0.912 | 0.642 · 0.745 | 0.722 · 0.869 |
| **six-head CNN, AdamW, SVD-PGA** | 0.674 [0.657, 0.690] | 0.838 [0.829, 0.848] | 0.746 [0.732, 0.758] | 0.667 · 0.814 | 0.625 · 0.839 | 0.737 · 0.911 | 0.665 · 0.781 | 0.701 · 0.867 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.695 [0.680, 0.710] | 0.836 [0.828, 0.846] | 0.740 [0.727, 0.752] | 0.670 · 0.864 | 0.673 · 0.829 | 0.773 · 0.908 | 0.644 · 0.767 | 0.710 · 0.866 |
| **six-head CNN, AdamW, UPGrad** | 0.682 [0.669, 0.695] | 0.845 [0.838, 0.852] | 0.751 [0.741, 0.762] | 0.651 · 0.870 | 0.700 · 0.863 | 0.698 · 0.909 | 0.654 · 0.790 | 0.735 · 0.875 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.488 · 0.558 | 0.496 · 0.953 | 0.508 · 0.359 | 0.519 · 0.703 |
| **six-head CNN, AdamW, MGDA** | 0.473 · 0.529 | 0.496 · 0.962 | 0.540 · 0.470 | 0.507 · 0.674 |
| **six-head CNN, AdamW, MGDA-GN** | 0.497 · 0.576 | 0.498 · 0.954 | 0.557 · 0.415 | 0.472 · 0.632 |
| **six-head CNN, AdamW, MGDA-LN** | 0.507 · 0.547 | 0.514 · 0.970 | 0.507 · 0.345 | 0.491 · 0.659 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.480 · 0.571 | 0.599 · 0.944 | 0.527 · 0.410 | 0.491 · 0.636 |
| **six-head CNN, AdamW, SVD-PGA** | 0.454 · 0.501 | 0.531 · 0.953 | 0.525 · 0.398 | 0.496 · 0.687 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.508 · 0.539 | 0.490 · 0.952 | 0.520 · 0.366 | 0.532 · 0.687 |
| **six-head CNN, AdamW, UPGrad** | 0.501 · 0.582 | 0.494 · 0.952 | 0.523 · 0.363 | 0.441 · 0.659 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.600 [0.582, 0.619] | 0.653 [0.630, 0.679] | 0.650 [0.636, 0.664] | 0.586 · 0.721 | 0.583 · 0.652 | 0.675 · 0.774 | 0.554 · 0.550 | 0.611 · 0.604 |
| **six-head CNN, AdamW, MGDA** | 0.598 [0.580, 0.617] | 0.633 [0.614, 0.660] | 0.644 [0.627, 0.661] | 0.542 · 0.710 | 0.587 · 0.616 | 0.710 · 0.793 | 0.561 · 0.550 | 0.626 · 0.651 |
| **six-head CNN, AdamW, MGDA-GN** | 0.593 [0.573, 0.613] | 0.611 [0.589, 0.637] | 0.629 [0.608, 0.648] | 0.508 · 0.653 | 0.584 · 0.598 | 0.677 · 0.735 | 0.605 · 0.546 | 0.615 · 0.564 |
| **six-head CNN, AdamW, MGDA-LN** | 0.591 [0.574, 0.610] | 0.614 [0.594, 0.638] | 0.621 [0.606, 0.637] | 0.549 · 0.755 | 0.623 · 0.630 | 0.699 · 0.755 | 0.555 · 0.543 | 0.636 · 0.621 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.598 [0.583, 0.612] | 0.621 [0.602, 0.648] | 0.645 [0.629, 0.662] | 0.589 · 0.701 | 0.578 · 0.646 | 0.665 · 0.771 | 0.542 · 0.524 | 0.620 · 0.565 |
| **six-head CNN, AdamW, SVD-PGA** | 0.575 [0.556, 0.594] | 0.640 [0.617, 0.666] | 0.638 [0.620, 0.655] | 0.574 · 0.698 | 0.561 · 0.655 | 0.610 · 0.809 | 0.563 · 0.519 | 0.605 · 0.566 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.601 [0.585, 0.618] | 0.630 [0.607, 0.653] | 0.625 [0.607, 0.644] | 0.589 · 0.741 | 0.603 · 0.604 | 0.696 · 0.767 | 0.488 · 0.492 | 0.619 · 0.585 |
| **six-head CNN, AdamW, UPGrad** | 0.562 [0.546, 0.579] | 0.630 [0.610, 0.654] | 0.635 [0.621, 0.651] | 0.538 · 0.742 | 0.603 · 0.651 | 0.548 · 0.780 | 0.526 · 0.566 | 0.642 · 0.586 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.488 · 0.558 | 0.508 · 0.359 | 0.519 · 0.703 |
| **six-head CNN, AdamW, MGDA** | 0.473 · 0.529 | 0.540 · 0.470 | 0.507 · 0.674 |
| **six-head CNN, AdamW, MGDA-GN** | 0.497 · 0.576 | 0.557 · 0.415 | 0.472 · 0.632 |
| **six-head CNN, AdamW, MGDA-LN** | 0.507 · 0.547 | 0.507 · 0.345 | 0.491 · 0.659 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.480 · 0.571 | 0.527 · 0.410 | 0.491 · 0.636 |
| **six-head CNN, AdamW, SVD-PGA** | 0.454 · 0.501 | 0.525 · 0.398 | 0.496 · 0.687 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.508 · 0.539 | 0.520 · 0.366 | 0.532 · 0.687 |
| **six-head CNN, AdamW, UPGrad** | 0.501 · 0.582 | 0.523 · 0.363 | 0.441 · 0.659 |
