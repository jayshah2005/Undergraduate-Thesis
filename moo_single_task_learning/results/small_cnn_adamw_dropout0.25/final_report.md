# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, UPGrad: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.910 [0.899, 0.921] | 0.976 [0.969, 0.982] | 0.990 [0.987, 0.992] | 0.630 · 0.750 | 0.985 · 1.000 | 0.980 · 0.999 | 0.980 · 0.996 | 0.975 · 0.988 |
| **six-head CNN, AdamW, MGDA** | 0.888 [0.875, 0.901] | 0.942 [0.930, 0.953] | 0.975 [0.970, 0.980] | 0.620 · 0.680 | 0.940 · 0.979 | 0.980 · 0.999 | 0.940 · 0.979 | 0.960 · 0.996 |
| **six-head CNN, AdamW, MGDA-GN** | 0.811 [0.797, 0.825] | 0.916 [0.902, 0.929] | 0.962 [0.956, 0.968] | 0.570 · 0.679 | 0.965 · 0.991 | 0.960 · 0.979 | 0.955 · 0.969 | 0.605 · 0.803 |
| **six-head CNN, AdamW, MGDA-LN** | 0.843 [0.825, 0.860] | 0.927 [0.914, 0.939] | 0.963 [0.956, 0.969] | 0.585 · 0.662 | 0.915 · 0.976 | 0.980 · 0.992 | 0.790 · 0.947 | 0.945 · 0.995 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.809 [0.790, 0.827] | 0.843 [0.824, 0.864] | 0.925 [0.915, 0.935] | 0.655 · 0.618 | 0.765 · 0.926 | 0.939 · 0.980 | 0.940 · 0.956 | 0.745 · 0.777 |
| **six-head CNN, AdamW, SVD-PGA** | 0.762 [0.747, 0.778] | 0.908 [0.898, 0.918] | 0.954 [0.948, 0.960] | 0.375 · 0.499 | 0.990 · 0.999 | 0.965 · 0.991 | 0.975 · 0.997 | 0.505 · 0.795 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.782 [0.767, 0.796] | 0.889 [0.878, 0.900] | 0.941 [0.934, 0.948] | 0.545 · 0.663 | 0.905 · 0.977 | 0.990 · 1.000 | 0.700 · 0.895 | 0.770 · 0.916 |
| **six-head CNN, AdamW, UPGrad** | 0.898 [0.889, 0.907] | 0.969 [0.963, 0.974] | 0.987 [0.984, 0.989] | 0.535 · 0.687 | 0.975 · 0.999 | 0.995 · 1.000 | 0.990 · 0.998 | 0.995 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.585 [0.578, 0.591] | 0.487 [0.463, 0.514] | 0.645 [0.634, 0.658] | 0.506 · 0.630 | 0.701 · 0.625 | 0.473 · 0.436 | 0.533 · 0.243 | 0.715 · 0.430 |
| **six-head CNN, AdamW, MGDA** | 0.570 [0.557, 0.582] | 0.482 [0.459, 0.509] | 0.645 [0.632, 0.659] | 0.543 · 0.535 | 0.699 · 0.649 | 0.500 · 0.547 | 0.529 · 0.270 | 0.704 · 0.444 |
| **six-head CNN, AdamW, MGDA-GN** | 0.635 [0.617, 0.653] | 0.481 [0.460, 0.508] | 0.666 [0.650, 0.682] | 0.706 · 0.600 | 0.699 · 0.630 | 0.545 · 0.505 | 0.550 · 0.210 | 0.673 · 0.467 |
| **six-head CNN, AdamW, MGDA-LN** | 0.642 [0.625, 0.659] | 0.467 [0.449, 0.495] | 0.667 [0.652, 0.682] | 0.648 · 0.540 | 0.691 · 0.634 | 0.535 · 0.538 | 0.462 · 0.178 | 0.699 · 0.428 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.562 [0.542, 0.582] | 0.438 [0.422, 0.464] | 0.625 [0.609, 0.641] | 0.477 · 0.455 | 0.695 · 0.628 | 0.520 · 0.533 | 0.551 · 0.244 | 0.623 · 0.422 |
| **six-head CNN, AdamW, SVD-PGA** | 0.584 [0.563, 0.605] | 0.461 [0.441, 0.483] | 0.630 [0.613, 0.646] | 0.553 · 0.568 | 0.674 · 0.601 | 0.531 · 0.554 | 0.558 · 0.189 | 0.677 · 0.445 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.612 [0.594, 0.631] | 0.460 [0.436, 0.491] | 0.636 [0.618, 0.655] | 0.632 · 0.548 | 0.695 · 0.523 | 0.527 · 0.425 | 0.511 · 0.213 | 0.709 · 0.446 |
| **six-head CNN, AdamW, UPGrad** | 0.594 [0.585, 0.602] | 0.451 [0.432, 0.475] | 0.637 [0.625, 0.650] | 0.529 · 0.518 | 0.701 · 0.507 | 0.489 · 0.448 | 0.546 · 0.221 | 0.710 · 0.421 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.483 · 0.494 | 0.435 · 0.515 | 0.560 · 0.144 |
| **six-head CNN, AdamW, MGDA** | 0.446 · 0.433 | 0.419 · 0.566 | 0.506 · 0.118 |
| **six-head CNN, AdamW, MGDA-GN** | 0.526 · 0.495 | 0.436 · 0.526 | 0.510 · 0.100 |
| **six-head CNN, AdamW, MGDA-LN** | 0.551 · 0.504 | 0.536 · 0.492 | 0.495 · 0.136 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.448 · 0.469 | 0.464 · 0.486 | 0.464 · 0.102 |
| **six-head CNN, AdamW, SVD-PGA** | 0.456 · 0.376 | 0.444 · 0.543 | 0.494 · 0.104 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.500 · 0.456 | 0.432 · 0.522 | 0.478 · 0.097 |
| **six-head CNN, AdamW, UPGrad** | 0.506 · 0.429 | 0.439 · 0.504 | 0.565 · 0.122 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.642 [0.635, 0.648] | 0.450 [0.425, 0.478] | 0.694 [0.683, 0.705] | 0.668 · 0.629 | 0.791 · 0.615 | 0.482 · 0.429 | 0.627 · 0.227 | 0.659 · 0.340 |
| **six-head CNN, AdamW, MGDA** | 0.627 [0.614, 0.638] | 0.464 [0.440, 0.492] | 0.732 [0.719, 0.743] | 0.585 · 0.508 | 0.741 · 0.616 | 0.500 · 0.541 | 0.625 · 0.256 | 0.788 · 0.441 |
| **six-head CNN, AdamW, MGDA-GN** | 0.708 [0.692, 0.725] | 0.462 [0.441, 0.487] | 0.731 [0.717, 0.745] | 0.778 · 0.577 | 0.773 · 0.619 | 0.609 · 0.497 | 0.636 · 0.195 | 0.739 · 0.458 |
| **six-head CNN, AdamW, MGDA-LN** | 0.698 [0.682, 0.713] | 0.443 [0.425, 0.471] | 0.721 [0.706, 0.736] | 0.755 · 0.534 | 0.757 · 0.612 | 0.552 · 0.528 | 0.483 · 0.165 | 0.788 · 0.426 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.608 [0.591, 0.627] | 0.400 [0.384, 0.426] | 0.677 [0.663, 0.691] | 0.420 · 0.378 | 0.773 · 0.612 | 0.549 · 0.510 | 0.630 · 0.227 | 0.711 · 0.413 |
| **six-head CNN, AdamW, SVD-PGA** | 0.657 [0.637, 0.675] | 0.437 [0.417, 0.460] | 0.702 [0.688, 0.716] | 0.628 · 0.548 | 0.748 · 0.588 | 0.547 · 0.529 | 0.645 · 0.174 | 0.777 · 0.443 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.684 [0.666, 0.702] | 0.436 [0.412, 0.468] | 0.700 [0.682, 0.717] | 0.736 · 0.539 | 0.745 · 0.501 | 0.568 · 0.420 | 0.604 · 0.199 | 0.775 · 0.439 |
| **six-head CNN, AdamW, UPGrad** | 0.677 [0.669, 0.684] | 0.435 [0.415, 0.458] | 0.722 [0.712, 0.732] | 0.675 · 0.509 | 0.791 · 0.493 | 0.493 · 0.442 | 0.636 · 0.213 | 0.800 · 0.421 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.483 · 0.494 | 0.400 · 0.004 | 0.435 · 0.515 | 0.560 · 0.144 |
| **six-head CNN, AdamW, MGDA** | 0.446 · 0.433 | 0.470 · 0.004 | 0.419 · 0.566 | 0.506 · 0.118 |
| **six-head CNN, AdamW, MGDA-GN** | 0.526 · 0.495 | 0.478 · 0.004 | 0.436 · 0.526 | 0.510 · 0.100 |
| **six-head CNN, AdamW, MGDA-LN** | 0.551 · 0.504 | 0.486 · 0.004 | 0.536 · 0.492 | 0.495 · 0.136 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.448 · 0.469 | 0.394 · 0.005 | 0.464 · 0.486 | 0.464 · 0.102 |
| **six-head CNN, AdamW, SVD-PGA** | 0.456 · 0.376 | 0.482 · 0.004 | 0.444 · 0.543 | 0.494 · 0.104 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.500 · 0.456 | 0.468 · 0.004 | 0.432 · 0.522 | 0.478 · 0.097 |
| **six-head CNN, AdamW, UPGrad** | 0.506 · 0.429 | 0.486 · 0.004 | 0.439 · 0.504 | 0.565 · 0.122 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.694 [0.680, 0.708] | 0.856 [0.846, 0.865] | 0.770 [0.758, 0.782] | 0.636 · 0.876 | 0.666 · 0.866 | 0.769 · 0.914 | 0.671 · 0.801 | 0.744 · 0.884 |
| **six-head CNN, AdamW, MGDA** | 0.690 [0.678, 0.701] | 0.830 [0.822, 0.839] | 0.738 [0.728, 0.747] | 0.625 · 0.803 | 0.684 · 0.846 | 0.766 · 0.910 | 0.667 · 0.783 | 0.734 · 0.861 |
| **six-head CNN, AdamW, MGDA-GN** | 0.683 [0.667, 0.699] | 0.842 [0.830, 0.853] | 0.752 [0.739, 0.765] | 0.628 · 0.832 | 0.673 · 0.835 | 0.687 · 0.890 | 0.692 · 0.800 | 0.670 · 0.845 |
| **six-head CNN, AdamW, MGDA-LN** | 0.693 [0.676, 0.711] | 0.832 [0.823, 0.843] | 0.746 [0.733, 0.759] | 0.663 · 0.850 | 0.675 · 0.824 | 0.744 · 0.909 | 0.683 · 0.780 | 0.712 · 0.866 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.661 [0.644, 0.679] | 0.832 [0.822, 0.842] | 0.725 [0.713, 0.739] | 0.652 · 0.872 | 0.690 · 0.858 | 0.708 · 0.900 | 0.677 · 0.765 | 0.649 · 0.869 |
| **six-head CNN, AdamW, SVD-PGA** | 0.709 [0.696, 0.721] | 0.847 [0.838, 0.855] | 0.760 [0.748, 0.771] | 0.670 · 0.826 | 0.686 · 0.822 | 0.774 · 0.899 | 0.681 · 0.802 | 0.728 · 0.868 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.659 [0.641, 0.676] | 0.825 [0.816, 0.833] | 0.717 [0.703, 0.730] | 0.637 · 0.863 | 0.636 · 0.851 | 0.697 · 0.896 | 0.713 · 0.820 | 0.637 · 0.811 |
| **six-head CNN, AdamW, UPGrad** | 0.685 [0.670, 0.699] | 0.854 [0.846, 0.863] | 0.768 [0.758, 0.777] | 0.598 · 0.869 | 0.661 · 0.858 | 0.710 · 0.907 | 0.677 · 0.792 | 0.728 · 0.878 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.499 · 0.582 | 0.481 · 0.954 | 0.517 · 0.441 | 0.508 · 0.734 |
| **six-head CNN, AdamW, MGDA** | 0.496 · 0.551 | 0.541 · 0.956 | 0.514 · 0.396 | 0.472 · 0.646 |
| **six-head CNN, AdamW, MGDA-GN** | 0.517 · 0.586 | 0.498 · 0.952 | 0.516 · 0.378 | 0.549 · 0.679 |
| **six-head CNN, AdamW, MGDA-LN** | 0.537 · 0.589 | 0.533 · 0.943 | 0.501 · 0.381 | 0.540 · 0.703 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.486 · 0.514 | 0.629 · 0.956 | 0.500 · 0.365 | 0.527 · 0.737 |
| **six-head CNN, AdamW, SVD-PGA** | 0.491 · 0.547 | 0.496 · 0.943 | 0.528 · 0.372 | 0.553 · 0.719 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.493 · 0.519 | 0.541 · 0.971 | 0.499 · 0.363 | 0.508 · 0.710 |
| **six-head CNN, AdamW, UPGrad** | 0.506 · 0.578 | 0.494 · 0.950 | 0.519 · 0.417 | 0.486 · 0.703 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.599 [0.582, 0.617] | 0.667 [0.640, 0.698] | 0.666 [0.648, 0.683] | 0.569 · 0.766 | 0.557 · 0.627 | 0.690 · 0.793 | 0.562 · 0.590 | 0.635 · 0.632 |
| **six-head CNN, AdamW, MGDA** | 0.590 [0.575, 0.604] | 0.619 [0.602, 0.642] | 0.631 [0.617, 0.646] | 0.534 · 0.672 | 0.578 · 0.611 | 0.669 · 0.763 | 0.562 · 0.575 | 0.644 · 0.594 |
| **six-head CNN, AdamW, MGDA-GN** | 0.589 [0.568, 0.610] | 0.625 [0.604, 0.652] | 0.639 [0.620, 0.657] | 0.590 · 0.698 | 0.564 · 0.592 | 0.633 · 0.741 | 0.543 · 0.598 | 0.508 · 0.509 |
| **six-head CNN, AdamW, MGDA-LN** | 0.612 [0.591, 0.632] | 0.646 [0.624, 0.670] | 0.645 [0.626, 0.663] | 0.584 · 0.706 | 0.625 · 0.683 | 0.637 · 0.770 | 0.594 · 0.605 | 0.640 · 0.589 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.581 [0.561, 0.601] | 0.641 [0.615, 0.669] | 0.614 [0.596, 0.631] | 0.562 · 0.738 | 0.579 · 0.686 | 0.681 · 0.758 | 0.559 · 0.541 | 0.617 · 0.655 |
| **six-head CNN, AdamW, SVD-PGA** | 0.610 [0.595, 0.625] | 0.661 [0.639, 0.686] | 0.653 [0.636, 0.670] | 0.594 · 0.745 | 0.579 · 0.589 | 0.701 · 0.802 | 0.530 · 0.582 | 0.638 · 0.560 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.568 [0.549, 0.588] | 0.618 [0.600, 0.638] | 0.603 [0.584, 0.622] | 0.562 · 0.722 | 0.589 · 0.648 | 0.543 · 0.763 | 0.585 · 0.571 | 0.605 · 0.652 |
| **six-head CNN, AdamW, UPGrad** | 0.583 [0.565, 0.600] | 0.653 [0.633, 0.677] | 0.658 [0.643, 0.673] | 0.557 · 0.713 | 0.553 · 0.629 | 0.572 · 0.781 | 0.538 · 0.570 | 0.626 · 0.610 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.499 · 0.582 | 0.517 · 0.441 | 0.508 · 0.734 |
| **six-head CNN, AdamW, MGDA** | 0.496 · 0.551 | 0.514 · 0.396 | 0.472 · 0.646 |
| **six-head CNN, AdamW, MGDA-GN** | 0.517 · 0.586 | 0.516 · 0.378 | 0.549 · 0.679 |
| **six-head CNN, AdamW, MGDA-LN** | 0.537 · 0.589 | 0.501 · 0.381 | 0.540 · 0.703 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.486 · 0.514 | 0.500 · 0.365 | 0.527 · 0.737 |
| **six-head CNN, AdamW, SVD-PGA** | 0.491 · 0.547 | 0.528 · 0.372 | 0.553 · 0.719 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.493 · 0.519 | 0.499 · 0.363 | 0.508 · 0.710 |
| **six-head CNN, AdamW, UPGrad** | 0.506 · 0.578 | 0.519 · 0.417 | 0.486 · 0.703 |
