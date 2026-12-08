# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 2, 4, 5; seeds 0–4 on folds 1, 3
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, UPGrad: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.869 [0.855, 0.883] | 0.926 [0.911, 0.940] | 0.971 [0.966, 0.976] | 0.545 · 0.662 | 0.935 · 0.968 | 0.985 · 1.000 | 0.960 · 0.976 | 0.920 · 0.988 |
| **six-head CNN, SGD, MGDA** | 0.870 [0.854, 0.885] | 0.918 [0.904, 0.931] | 0.964 [0.958, 0.969] | 0.630 · 0.592 | 0.920 · 0.991 | 0.995 · 1.000 | 0.930 · 0.963 | 0.875 · 0.955 |
| **six-head CNN, SGD, MGDA-GN** | 0.853 [0.837, 0.869] | 0.942 [0.934, 0.949] | 0.975 [0.971, 0.978] | 0.540 · 0.641 | 0.970 · 1.000 | 0.990 · 1.000 | 0.810 · 0.908 | 0.955 · 1.000 |
| **six-head CNN, SGD, MGDA-LN** | 0.852 [0.836, 0.868] | 0.925 [0.911, 0.938] | 0.965 [0.958, 0.971] | 0.545 · 0.618 | 0.940 · 0.989 | 0.995 · 1.000 | 0.925 · 0.966 | 0.855 · 0.939 |
| **six-head CNN, SGD, MGDA-LGN** | 0.868 [0.855, 0.880] | 0.961 [0.954, 0.967] | 0.984 [0.981, 0.987] | 0.430 · 0.584 | 0.985 · 0.999 | 0.995 · 1.000 | 0.970 · 0.987 | 0.960 · 1.000 |
| **six-head CNN, SGD, SVD-PGA** | 0.876 [0.863, 0.888] | 0.945 [0.934, 0.954] | 0.975 [0.969, 0.980] | 0.520 · 0.643 | 0.950 · 0.993 | 0.990 · 1.000 | 0.950 · 0.986 | 0.970 · 0.996 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.878 [0.867, 0.889] | 0.955 [0.947, 0.962] | 0.979 [0.975, 0.983] | 0.485 · 0.621 | 0.965 · 1.000 | 0.995 · 1.000 | 0.980 · 0.998 | 0.965 · 0.994 |
| **six-head CNN, SGD, UPGrad** | 0.887 [0.875, 0.899] | 0.960 [0.953, 0.966] | 0.983 [0.980, 0.985] | 0.580 · 0.626 | 0.990 · 0.996 | 0.980 · 0.999 | 0.990 · 0.991 | 0.895 · 0.990 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.647 [0.632, 0.663] | 0.486 [0.463, 0.518] | 0.682 [0.667, 0.697] | 0.603 · 0.505 | 0.701 · 0.587 | 0.666 · 0.519 | 0.548 · 0.274 | 0.686 · 0.426 |
| **six-head CNN, SGD, MGDA** | 0.536 [0.518, 0.554] | 0.381 [0.363, 0.408] | 0.587 [0.572, 0.602] | 0.363 · 0.332 | 0.697 · 0.658 | 0.495 · 0.427 | 0.547 · 0.222 | 0.662 · 0.403 |
| **six-head CNN, SGD, MGDA-GN** | 0.629 [0.616, 0.644] | 0.502 [0.483, 0.527] | 0.684 [0.672, 0.695] | 0.657 · 0.578 | 0.701 · 0.627 | 0.495 · 0.434 | 0.582 · 0.255 | 0.700 · 0.472 |
| **six-head CNN, SGD, MGDA-LN** | 0.614 [0.598, 0.630] | 0.502 [0.478, 0.531] | 0.696 [0.683, 0.708] | 0.681 · 0.553 | 0.709 · 0.614 | 0.537 · 0.600 | 0.511 · 0.212 | 0.644 · 0.387 |
| **six-head CNN, SGD, MGDA-LGN** | 0.612 [0.597, 0.626] | 0.467 [0.448, 0.488] | 0.640 [0.625, 0.655] | 0.666 · 0.580 | 0.701 · 0.638 | 0.495 · 0.426 | 0.514 · 0.222 | 0.703 · 0.444 |
| **six-head CNN, SGD, SVD-PGA** | 0.618 [0.605, 0.631] | 0.494 [0.471, 0.522] | 0.680 [0.665, 0.694] | 0.651 · 0.595 | 0.709 · 0.565 | 0.500 · 0.490 | 0.562 · 0.220 | 0.708 · 0.431 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.619 [0.601, 0.636] | 0.516 [0.496, 0.537] | 0.681 [0.670, 0.693] | 0.638 · 0.566 | 0.654 · 0.632 | 0.509 · 0.539 | 0.455 · 0.203 | 0.695 · 0.445 |
| **six-head CNN, SGD, UPGrad** | 0.625 [0.613, 0.637] | 0.486 [0.463, 0.511] | 0.666 [0.653, 0.679] | 0.670 · 0.586 | 0.701 · 0.606 | 0.546 · 0.384 | 0.533 · 0.237 | 0.686 · 0.408 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.485 · 0.477 | 0.522 · 0.523 | 0.530 · 0.177 |
| **six-head CNN, SGD, MGDA** | 0.467 · 0.359 | 0.445 · 0.530 | 0.541 · 0.149 |
| **six-head CNN, SGD, MGDA-GN** | 0.524 · 0.538 | 0.493 · 0.553 | 0.506 · 0.119 |
| **six-head CNN, SGD, MGDA-LN** | 0.495 · 0.483 | 0.433 · 0.531 | 0.498 · 0.118 |
| **six-head CNN, SGD, MGDA-LGN** | 0.511 · 0.390 | 0.426 · 0.540 | 0.549 · 0.174 |
| **six-head CNN, SGD, SVD-PGA** | 0.527 · 0.562 | 0.438 · 0.535 | 0.523 · 0.193 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.568 · 0.515 | 0.472 · 0.571 | 0.529 · 0.144 |
| **six-head CNN, SGD, UPGrad** | 0.501 · 0.501 | 0.427 · 0.526 | 0.493 · 0.104 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.708 [0.692, 0.723] | 0.438 [0.415, 0.470] | 0.741 [0.727, 0.755] | 0.706 · 0.499 | 0.791 · 0.575 | 0.703 · 0.514 | 0.598 · 0.183 | 0.721 · 0.417 |
| **six-head CNN, SGD, MGDA** | 0.589 [0.571, 0.606] | 0.351 [0.333, 0.379] | 0.674 [0.660, 0.687] | 0.386 · 0.256 | 0.772 · 0.644 | 0.496 · 0.425 | 0.627 · 0.214 | 0.737 · 0.394 |
| **six-head CNN, SGD, MGDA-GN** | 0.696 [0.683, 0.708] | 0.491 [0.470, 0.516] | 0.762 [0.753, 0.771] | 0.758 · 0.572 | 0.791 · 0.613 | 0.496 · 0.430 | 0.647 · 0.242 | 0.781 · 0.468 |
| **six-head CNN, SGD, MGDA-LN** | 0.674 [0.658, 0.690] | 0.480 [0.455, 0.510] | 0.756 [0.745, 0.767] | 0.768 · 0.544 | 0.744 · 0.599 | 0.551 · 0.595 | 0.607 · 0.209 | 0.702 · 0.359 |
| **six-head CNN, SGD, MGDA-LGN** | 0.678 [0.664, 0.692] | 0.447 [0.427, 0.469] | 0.715 [0.701, 0.728] | 0.754 · 0.570 | 0.784 · 0.618 | 0.496 · 0.420 | 0.603 · 0.206 | 0.764 · 0.434 |
| **six-head CNN, SGD, SVD-PGA** | 0.669 [0.658, 0.681] | 0.475 [0.451, 0.502] | 0.744 [0.732, 0.756] | 0.749 · 0.591 | 0.677 · 0.543 | 0.500 · 0.485 | 0.648 · 0.207 | 0.795 · 0.426 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.662 [0.645, 0.679] | 0.487 [0.466, 0.509] | 0.730 [0.719, 0.741] | 0.738 · 0.556 | 0.673 · 0.585 | 0.509 · 0.531 | 0.484 · 0.189 | 0.778 · 0.442 |
| **six-head CNN, SGD, UPGrad** | 0.687 [0.673, 0.700] | 0.459 [0.436, 0.485] | 0.734 [0.722, 0.745] | 0.761 · 0.585 | 0.761 · 0.590 | 0.601 · 0.381 | 0.627 · 0.231 | 0.692 · 0.304 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.485 · 0.477 | 0.426 · 0.005 | 0.522 · 0.523 | 0.530 · 0.177 |
| **six-head CNN, SGD, MGDA** | 0.467 · 0.359 | 0.454 · 0.004 | 0.445 · 0.530 | 0.541 · 0.149 |
| **six-head CNN, SGD, MGDA-GN** | 0.524 · 0.538 | 0.498 · 0.005 | 0.493 · 0.553 | 0.506 · 0.119 |
| **six-head CNN, SGD, MGDA-LN** | 0.495 · 0.483 | 0.458 · 0.005 | 0.433 · 0.531 | 0.498 · 0.118 |
| **six-head CNN, SGD, MGDA-LGN** | 0.511 · 0.390 | 0.480 · 0.006 | 0.426 · 0.540 | 0.549 · 0.174 |
| **six-head CNN, SGD, SVD-PGA** | 0.527 · 0.562 | 0.434 · 0.004 | 0.438 · 0.535 | 0.523 · 0.193 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.568 · 0.515 | 0.456 · 0.004 | 0.472 · 0.571 | 0.529 · 0.144 |
| **six-head CNN, SGD, UPGrad** | 0.501 · 0.501 | 0.432 · 0.005 | 0.427 · 0.526 | 0.493 · 0.104 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.686 [0.673, 0.697] | 0.833 [0.824, 0.842] | 0.739 [0.727, 0.750] | 0.641 · 0.859 | 0.681 · 0.852 | 0.772 · 0.912 | 0.677 · 0.786 | 0.685 · 0.805 |
| **six-head CNN, SGD, MGDA** | 0.673 [0.658, 0.687] | 0.837 [0.826, 0.849] | 0.749 [0.738, 0.761] | 0.677 · 0.814 | 0.611 · 0.851 | 0.776 · 0.908 | 0.621 · 0.769 | 0.709 · 0.864 |
| **six-head CNN, SGD, MGDA-GN** | 0.688 [0.675, 0.701] | 0.838 [0.831, 0.845] | 0.754 [0.744, 0.763] | 0.661 · 0.835 | 0.681 · 0.869 | 0.768 · 0.910 | 0.667 · 0.795 | 0.705 · 0.871 |
| **six-head CNN, SGD, MGDA-LN** | 0.704 [0.692, 0.716] | 0.838 [0.828, 0.848] | 0.754 [0.742, 0.766] | 0.663 · 0.805 | 0.667 · 0.848 | 0.787 · 0.911 | 0.681 · 0.780 | 0.725 · 0.871 |
| **six-head CNN, SGD, MGDA-LGN** | 0.669 [0.651, 0.687] | 0.830 [0.819, 0.842] | 0.737 [0.723, 0.750] | 0.639 · 0.862 | 0.665 · 0.849 | 0.700 · 0.908 | 0.637 · 0.765 | 0.735 · 0.875 |
| **six-head CNN, SGD, SVD-PGA** | 0.671 [0.653, 0.687] | 0.826 [0.815, 0.839] | 0.735 [0.722, 0.747] | 0.628 · 0.807 | 0.680 · 0.853 | 0.771 · 0.909 | 0.677 · 0.796 | 0.622 · 0.874 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.703 [0.689, 0.716] | 0.839 [0.831, 0.847] | 0.742 [0.728, 0.755] | 0.661 · 0.823 | 0.671 · 0.857 | 0.752 · 0.914 | 0.681 · 0.813 | 0.733 · 0.867 |
| **six-head CNN, SGD, UPGrad** | 0.688 [0.674, 0.701] | 0.855 [0.848, 0.862] | 0.756 [0.745, 0.767] | 0.654 · 0.848 | 0.686 · 0.856 | 0.706 · 0.912 | 0.675 · 0.782 | 0.721 · 0.873 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.486 · 0.523 | 0.498 · 0.955 | 0.512 · 0.378 | 0.507 · 0.682 |
| **six-head CNN, SGD, MGDA** | 0.462 · 0.504 | 0.496 · 0.961 | 0.533 · 0.407 | 0.527 · 0.679 |
| **six-head CNN, SGD, MGDA-GN** | 0.481 · 0.555 | 0.537 · 0.954 | 0.513 · 0.452 | 0.511 · 0.674 |
| **six-head CNN, SGD, MGDA-LN** | 0.485 · 0.570 | 0.537 · 0.946 | 0.522 · 0.432 | 0.545 · 0.700 |
| **six-head CNN, SGD, MGDA-LGN** | 0.501 · 0.555 | 0.527 · 0.954 | 0.504 · 0.399 | 0.475 · 0.708 |
| **six-head CNN, SGD, SVD-PGA** | 0.485 · 0.550 | 0.498 · 0.956 | 0.497 · 0.355 | 0.516 · 0.672 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.490 · 0.500 | 0.496 · 0.959 | 0.547 · 0.424 | 0.549 · 0.691 |
| **six-head CNN, SGD, UPGrad** | 0.494 · 0.553 | 0.545 · 0.972 | 0.522 · 0.419 | 0.483 · 0.669 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.599 [0.584, 0.613] | 0.606 [0.588, 0.632] | 0.619 [0.603, 0.636] | 0.560 · 0.694 | 0.577 · 0.569 | 0.691 · 0.769 | 0.560 · 0.566 | 0.653 · 0.574 |
| **six-head CNN, SGD, MGDA** | 0.602 [0.584, 0.619] | 0.633 [0.616, 0.653] | 0.637 [0.619, 0.654] | 0.602 · 0.725 | 0.578 · 0.577 | 0.692 · 0.768 | 0.547 · 0.512 | 0.631 · 0.575 |
| **six-head CNN, SGD, MGDA-GN** | 0.600 [0.584, 0.615] | 0.639 [0.625, 0.655] | 0.653 [0.639, 0.665] | 0.589 · 0.726 | 0.577 · 0.627 | 0.685 · 0.781 | 0.555 · 0.562 | 0.646 · 0.641 |
| **six-head CNN, SGD, MGDA-LN** | 0.613 [0.601, 0.627] | 0.651 [0.633, 0.674] | 0.654 [0.637, 0.670] | 0.584 · 0.713 | 0.585 · 0.676 | 0.711 · 0.764 | 0.560 · 0.557 | 0.629 · 0.606 |
| **six-head CNN, SGD, MGDA-LGN** | 0.575 [0.553, 0.597] | 0.633 [0.608, 0.661] | 0.630 [0.611, 0.649] | 0.566 · 0.726 | 0.571 · 0.643 | 0.563 · 0.776 | 0.550 · 0.545 | 0.676 · 0.630 |
| **six-head CNN, SGD, SVD-PGA** | 0.579 [0.560, 0.598] | 0.617 [0.599, 0.642] | 0.621 [0.604, 0.638] | 0.548 · 0.698 | 0.578 · 0.605 | 0.681 · 0.770 | 0.553 · 0.591 | 0.573 · 0.588 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.593 [0.577, 0.609] | 0.630 [0.610, 0.653] | 0.626 [0.606, 0.644] | 0.585 · 0.725 | 0.574 · 0.579 | 0.630 · 0.797 | 0.521 · 0.578 | 0.633 · 0.605 |
| **six-head CNN, SGD, UPGrad** | 0.585 [0.569, 0.601] | 0.635 [0.616, 0.658] | 0.640 [0.624, 0.655] | 0.575 · 0.701 | 0.612 · 0.634 | 0.560 · 0.788 | 0.561 · 0.572 | 0.621 · 0.593 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.486 · 0.523 | 0.512 · 0.378 | 0.507 · 0.682 |
| **six-head CNN, SGD, MGDA** | 0.462 · 0.504 | 0.533 · 0.407 | 0.527 · 0.679 |
| **six-head CNN, SGD, MGDA-GN** | 0.481 · 0.555 | 0.513 · 0.452 | 0.511 · 0.674 |
| **six-head CNN, SGD, MGDA-LN** | 0.485 · 0.570 | 0.522 · 0.432 | 0.545 · 0.700 |
| **six-head CNN, SGD, MGDA-LGN** | 0.501 · 0.555 | 0.504 · 0.399 | 0.475 · 0.708 |
| **six-head CNN, SGD, SVD-PGA** | 0.485 · 0.550 | 0.497 · 0.355 | 0.516 · 0.672 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.490 · 0.500 | 0.547 · 0.424 | 0.549 · 0.691 |
| **six-head CNN, SGD, UPGrad** | 0.494 · 0.553 | 0.522 · 0.419 | 0.483 · 0.669 |
