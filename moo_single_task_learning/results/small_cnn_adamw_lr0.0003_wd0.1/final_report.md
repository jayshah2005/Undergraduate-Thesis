# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_lr0.0003_wd0.1`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4
- six-head CNN, AdamW, MGDA: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.907 [0.895, 0.919] | 0.965 [0.957, 0.973] | 0.986 [0.983, 0.989] | 0.630 · 0.661 | 0.965 · 0.999 | 0.990 · 0.992 | 0.990 · 0.998 | 0.960 · 0.998 |
| **six-head CNN, AdamW, MGDA** | 0.864 [0.848, 0.880] | 0.929 [0.919, 0.939] | 0.971 [0.966, 0.975] | 0.505 · 0.597 | 0.960 · 0.994 | 0.970 · 0.984 | 0.925 · 0.996 | 0.960 · 0.996 |
| **six-head CNN, AdamW, MGDA-GN** | 0.835 [0.819, 0.851] | 0.919 [0.906, 0.932] | 0.962 [0.956, 0.968] | 0.535 · 0.608 | 0.915 · 0.989 | 0.944 · 0.985 | 0.925 · 0.973 | 0.855 · 0.961 |
| **six-head CNN, AdamW, MGDA-LN** | 0.840 [0.825, 0.856] | 0.938 [0.928, 0.947] | 0.972 [0.967, 0.976] | 0.480 · 0.635 | 0.935 · 0.982 | 0.975 · 1.000 | 0.890 · 0.981 | 0.920 · 0.990 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.872 [0.857, 0.887] | 0.933 [0.924, 0.942] | 0.968 [0.964, 0.973] | 0.565 · 0.624 | 0.970 · 0.999 | 0.969 · 0.998 | 0.950 · 0.993 | 0.905 · 0.999 |
| **six-head CNN, AdamW, SVD-PGA** | 0.860 [0.845, 0.875] | 0.932 [0.918, 0.946] | 0.967 [0.960, 0.974] | 0.590 · 0.658 | 0.940 · 0.978 | 0.945 · 0.972 | 0.960 · 0.993 | 0.865 · 0.990 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.858 [0.846, 0.870] | 0.955 [0.945, 0.963] | 0.979 [0.973, 0.984] | 0.510 · 0.750 | 0.940 · 0.998 | 0.965 · 0.984 | 0.965 · 0.993 | 0.910 · 0.972 |
| **six-head CNN, AdamW, UPGrad** | 0.886 [0.875, 0.897] | 0.962 [0.954, 0.970] | 0.983 [0.979, 0.987] | 0.560 · 0.662 | 0.975 · 0.999 | 0.970 · 0.997 | 0.995 · 0.999 | 0.930 · 0.993 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.598 [0.584, 0.611] | 0.470 [0.453, 0.492] | 0.661 [0.651, 0.671] | 0.585 · 0.529 | 0.709 · 0.617 | 0.484 · 0.460 | 0.533 · 0.230 | 0.687 · 0.438 |
| **six-head CNN, AdamW, MGDA** | 0.628 [0.606, 0.651] | 0.480 [0.459, 0.509] | 0.672 [0.656, 0.688] | 0.503 · 0.450 | 0.709 · 0.573 | 0.630 · 0.686 | 0.584 · 0.235 | 0.657 · 0.450 |
| **six-head CNN, AdamW, MGDA-GN** | 0.638 [0.621, 0.656] | 0.485 [0.457, 0.517] | 0.673 [0.656, 0.691] | 0.692 · 0.584 | 0.674 · 0.606 | 0.622 · 0.565 | 0.533 · 0.220 | 0.700 · 0.415 |
| **six-head CNN, AdamW, MGDA-LN** | 0.605 [0.591, 0.619] | 0.443 [0.424, 0.469] | 0.643 [0.627, 0.658] | 0.620 · 0.509 | 0.703 · 0.641 | 0.498 · 0.440 | 0.511 · 0.179 | 0.718 · 0.434 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.618 [0.599, 0.635] | 0.461 [0.439, 0.487] | 0.658 [0.643, 0.672] | 0.684 · 0.589 | 0.662 · 0.628 | 0.532 · 0.513 | 0.511 · 0.192 | 0.711 · 0.444 |
| **six-head CNN, AdamW, SVD-PGA** | 0.634 [0.617, 0.650] | 0.497 [0.472, 0.527] | 0.692 [0.676, 0.709] | 0.565 · 0.575 | 0.695 · 0.605 | 0.647 · 0.572 | 0.533 · 0.194 | 0.702 · 0.455 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.607 [0.594, 0.620] | 0.464 [0.447, 0.491] | 0.656 [0.643, 0.668] | 0.493 · 0.555 | 0.703 · 0.667 | 0.500 · 0.526 | 0.521 · 0.239 | 0.690 · 0.447 |
| **six-head CNN, AdamW, UPGrad** | 0.626 [0.606, 0.645] | 0.440 [0.416, 0.476] | 0.646 [0.627, 0.663] | 0.665 · 0.560 | 0.685 · 0.556 | 0.560 · 0.568 | 0.548 · 0.218 | 0.686 · 0.441 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.505 · 0.531 | 0.423 · 0.492 | 0.543 · 0.118 |
| **six-head CNN, AdamW, MGDA** | 0.550 · 0.541 | 0.512 · 0.525 | 0.551 · 0.115 |
| **six-head CNN, AdamW, MGDA-GN** | 0.498 · 0.491 | 0.462 · 0.535 | 0.536 · 0.234 |
| **six-head CNN, AdamW, MGDA-LN** | 0.499 · 0.382 | 0.443 · 0.494 | 0.503 · 0.117 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.559 · 0.531 | 0.407 · 0.476 | 0.496 · 0.131 |
| **six-head CNN, AdamW, SVD-PGA** | 0.531 · 0.573 | 0.475 · 0.523 | 0.529 · 0.146 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.556 · 0.592 | 0.489 · 0.476 | 0.541 · 0.190 |
| **six-head CNN, AdamW, UPGrad** | 0.495 · 0.433 | 0.464 · 0.470 | 0.525 · 0.158 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.662 [0.649, 0.674] | 0.444 [0.427, 0.468] | 0.721 [0.711, 0.730] | 0.692 · 0.515 | 0.795 · 0.606 | 0.489 · 0.456 | 0.627 · 0.213 | 0.717 · 0.416 |
| **six-head CNN, AdamW, MGDA** | 0.664 [0.643, 0.682] | 0.451 [0.428, 0.480] | 0.726 [0.712, 0.739] | 0.501 · 0.408 | 0.791 · 0.563 | 0.644 · 0.665 | 0.653 · 0.221 | 0.677 · 0.428 |
| **six-head CNN, AdamW, MGDA-GN** | 0.707 [0.690, 0.724] | 0.468 [0.442, 0.501] | 0.746 [0.733, 0.759] | 0.780 · 0.575 | 0.759 · 0.596 | 0.642 · 0.534 | 0.627 · 0.212 | 0.749 · 0.407 |
| **six-head CNN, AdamW, MGDA-LN** | 0.672 [0.660, 0.684] | 0.423 [0.405, 0.450] | 0.720 [0.707, 0.735] | 0.732 · 0.502 | 0.740 · 0.619 | 0.502 · 0.437 | 0.607 · 0.166 | 0.798 · 0.431 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.685 [0.667, 0.701] | 0.445 [0.423, 0.473] | 0.734 [0.720, 0.748] | 0.772 · 0.582 | 0.736 · 0.609 | 0.538 · 0.502 | 0.591 · 0.174 | 0.793 · 0.440 |
| **six-head CNN, AdamW, SVD-PGA** | 0.715 [0.699, 0.730] | 0.479 [0.455, 0.510] | 0.747 [0.733, 0.762] | 0.707 · 0.569 | 0.784 · 0.592 | 0.670 · 0.532 | 0.627 · 0.180 | 0.768 · 0.450 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.656 [0.644, 0.668] | 0.435 [0.418, 0.462] | 0.708 [0.697, 0.718] | 0.575 · 0.543 | 0.762 · 0.650 | 0.500 · 0.501 | 0.562 · 0.237 | 0.775 · 0.442 |
| **six-head CNN, AdamW, UPGrad** | 0.700 [0.682, 0.716] | 0.425 [0.402, 0.460] | 0.724 [0.710, 0.737] | 0.766 · 0.552 | 0.763 · 0.542 | 0.580 · 0.555 | 0.633 · 0.206 | 0.769 · 0.439 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.505 · 0.531 | 0.448 · 0.004 | 0.423 · 0.492 | 0.543 · 0.118 |
| **six-head CNN, AdamW, MGDA** | 0.550 · 0.541 | 0.365 · 0.004 | 0.512 · 0.525 | 0.551 · 0.115 |
| **six-head CNN, AdamW, MGDA-GN** | 0.498 · 0.491 | 0.478 · 0.006 | 0.462 · 0.535 | 0.536 · 0.234 |
| **six-head CNN, AdamW, MGDA-LN** | 0.499 · 0.382 | 0.466 · 0.005 | 0.443 · 0.494 | 0.503 · 0.117 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.559 · 0.531 | 0.494 · 0.005 | 0.407 · 0.476 | 0.496 · 0.131 |
| **six-head CNN, AdamW, SVD-PGA** | 0.531 · 0.573 | 0.492 · 0.004 | 0.475 · 0.523 | 0.529 · 0.146 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.556 · 0.592 | 0.430 · 0.005 | 0.489 · 0.476 | 0.541 · 0.190 |
| **six-head CNN, AdamW, UPGrad** | 0.495 · 0.433 | 0.494 · 0.004 | 0.464 · 0.470 | 0.525 · 0.158 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.686 [0.671, 0.700] | 0.848 [0.840, 0.855] | 0.748 [0.739, 0.757] | 0.674 · 0.834 | 0.703 · 0.876 | 0.723 · 0.905 | 0.681 · 0.796 | 0.677 · 0.867 |
| **six-head CNN, AdamW, MGDA** | 0.683 [0.671, 0.694] | 0.827 [0.815, 0.840] | 0.731 [0.721, 0.741] | 0.653 · 0.795 | 0.704 · 0.848 | 0.734 · 0.883 | 0.671 · 0.802 | 0.689 · 0.876 |
| **six-head CNN, AdamW, MGDA-GN** | 0.694 [0.677, 0.710] | 0.842 [0.833, 0.852] | 0.751 [0.738, 0.765] | 0.604 · 0.826 | 0.698 · 0.819 | 0.777 · 0.901 | 0.673 · 0.803 | 0.716 · 0.867 |
| **six-head CNN, AdamW, MGDA-LN** | 0.693 [0.676, 0.711] | 0.840 [0.829, 0.851] | 0.752 [0.740, 0.764] | 0.670 · 0.862 | 0.680 · 0.807 | 0.737 · 0.905 | 0.667 · 0.807 | 0.717 · 0.880 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.675 [0.659, 0.691] | 0.847 [0.838, 0.855] | 0.749 [0.738, 0.760] | 0.655 · 0.863 | 0.622 · 0.819 | 0.739 · 0.912 | 0.652 · 0.791 | 0.697 · 0.870 |
| **six-head CNN, AdamW, SVD-PGA** | 0.686 [0.671, 0.701] | 0.839 [0.831, 0.848] | 0.745 [0.733, 0.755] | 0.677 · 0.849 | 0.657 · 0.817 | 0.712 · 0.899 | 0.667 · 0.801 | 0.726 · 0.878 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.700 [0.684, 0.714] | 0.840 [0.832, 0.848] | 0.755 [0.744, 0.765] | 0.677 · 0.796 | 0.681 · 0.842 | 0.748 · 0.908 | 0.679 · 0.789 | 0.724 · 0.871 |
| **six-head CNN, AdamW, UPGrad** | 0.701 [0.686, 0.715] | 0.857 [0.847, 0.866] | 0.762 [0.750, 0.775] | 0.643 · 0.862 | 0.694 · 0.862 | 0.765 · 0.905 | 0.669 · 0.796 | 0.725 · 0.879 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.478 · 0.552 | 0.498 · 0.960 | 0.493 · 0.323 | 0.517 · 0.698 |
| **six-head CNN, AdamW, MGDA** | 0.492 · 0.532 | 0.485 · 0.967 | 0.505 · 0.350 | 0.488 · 0.646 |
| **six-head CNN, AdamW, MGDA-GN** | 0.487 · 0.539 | 0.547 · 0.960 | 0.549 · 0.465 | 0.524 · 0.709 |
| **six-head CNN, AdamW, MGDA-LN** | 0.497 · 0.567 | 0.541 · 0.965 | 0.519 · 0.387 | 0.520 · 0.701 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.479 · 0.513 | 0.529 · 0.962 | 0.519 · 0.392 | 0.531 · 0.751 |
| **six-head CNN, AdamW, SVD-PGA** | 0.499 · 0.536 | 0.490 · 0.962 | 0.523 · 0.411 | 0.503 · 0.691 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.515 · 0.548 | 0.496 · 0.951 | 0.517 · 0.385 | 0.509 · 0.719 |
| **six-head CNN, AdamW, UPGrad** | 0.489 · 0.542 | 0.494 · 0.959 | 0.530 · 0.393 | 0.554 · 0.730 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.582 [0.563, 0.599] | 0.634 [0.614, 0.657] | 0.626 [0.612, 0.641] | 0.592 · 0.727 | 0.583 · 0.668 | 0.596 · 0.767 | 0.567 · 0.551 | 0.614 · 0.565 |
| **six-head CNN, AdamW, MGDA** | 0.598 [0.584, 0.612] | 0.616 [0.599, 0.640] | 0.623 [0.611, 0.635] | 0.592 · 0.709 | 0.614 · 0.611 | 0.634 · 0.733 | 0.562 · 0.527 | 0.638 · 0.635 |
| **six-head CNN, AdamW, MGDA-GN** | 0.600 [0.580, 0.620] | 0.654 [0.635, 0.676] | 0.646 [0.627, 0.665] | 0.522 · 0.710 | 0.597 · 0.684 | 0.703 · 0.771 | 0.554 · 0.533 | 0.626 · 0.567 |
| **six-head CNN, AdamW, MGDA-LN** | 0.597 [0.577, 0.619] | 0.651 [0.632, 0.674] | 0.648 [0.632, 0.665] | 0.592 · 0.746 | 0.604 · 0.660 | 0.635 · 0.776 | 0.546 · 0.558 | 0.614 · 0.637 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.588 [0.569, 0.609] | 0.661 [0.642, 0.682] | 0.642 [0.627, 0.658] | 0.589 · 0.763 | 0.594 · 0.624 | 0.626 · 0.803 | 0.495 · 0.540 | 0.631 · 0.601 |
| **six-head CNN, AdamW, SVD-PGA** | 0.589 [0.571, 0.608] | 0.636 [0.620, 0.657] | 0.637 [0.621, 0.652] | 0.602 · 0.741 | 0.593 · 0.626 | 0.587 · 0.748 | 0.509 · 0.578 | 0.673 · 0.632 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.615 [0.596, 0.634] | 0.660 [0.644, 0.682] | 0.652 [0.637, 0.668] | 0.602 · 0.719 | 0.603 · 0.680 | 0.673 · 0.781 | 0.583 · 0.556 | 0.630 · 0.603 |
| **six-head CNN, AdamW, UPGrad** | 0.592 [0.573, 0.612] | 0.654 [0.629, 0.682] | 0.646 [0.626, 0.665] | 0.559 · 0.712 | 0.586 · 0.609 | 0.665 · 0.799 | 0.516 · 0.559 | 0.629 · 0.642 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.478 · 0.552 | 0.493 · 0.323 | 0.517 · 0.698 |
| **six-head CNN, AdamW, MGDA** | 0.492 · 0.532 | 0.505 · 0.350 | 0.488 · 0.646 |
| **six-head CNN, AdamW, MGDA-GN** | 0.487 · 0.539 | 0.549 · 0.465 | 0.524 · 0.709 |
| **six-head CNN, AdamW, MGDA-LN** | 0.497 · 0.567 | 0.519 · 0.387 | 0.520 · 0.701 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.479 · 0.513 | 0.519 · 0.392 | 0.531 · 0.751 |
| **six-head CNN, AdamW, SVD-PGA** | 0.499 · 0.536 | 0.523 · 0.411 | 0.503 · 0.691 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.515 · 0.548 | 0.517 · 0.385 | 0.509 · 0.719 |
| **six-head CNN, AdamW, UPGrad** | 0.489 · 0.542 | 0.530 · 0.393 | 0.554 · 0.730 |
