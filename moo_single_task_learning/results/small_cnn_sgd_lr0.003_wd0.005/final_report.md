# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.897 [0.883, 0.910] | 0.946 [0.934, 0.957] | 0.977 [0.972, 0.981] | 0.665 · 0.683 | 0.975 · 0.995 | 0.995 · 1.000 | 0.955 · 0.978 | 0.895 · 0.964 |
| **six-head CNN, SGD, MGDA** | 0.880 [0.865, 0.894] | 0.940 [0.931, 0.949] | 0.975 [0.970, 0.979] | 0.605 · 0.643 | 0.910 · 0.993 | 0.995 · 1.000 | 0.910 · 0.944 | 0.980 · 0.999 |
| **six-head CNN, SGD, MGDA-GN** | 0.864 [0.847, 0.881] | 0.939 [0.930, 0.948] | 0.973 [0.968, 0.977] | 0.600 · 0.657 | 0.890 · 0.976 | 0.990 · 1.000 | 0.915 · 0.967 | 0.925 · 0.986 |
| **six-head CNN, SGD, MGDA-LN** | 0.870 [0.855, 0.884] | 0.950 [0.939, 0.959] | 0.977 [0.972, 0.982] | 0.585 · 0.678 | 0.935 · 0.992 | 0.990 · 1.000 | 0.910 · 0.957 | 0.930 · 0.993 |
| **six-head CNN, SGD, MGDA-LGN** | 0.871 [0.856, 0.885] | 0.943 [0.933, 0.953] | 0.976 [0.971, 0.980] | 0.585 · 0.666 | 0.930 · 0.983 | 0.970 · 0.998 | 0.965 · 0.979 | 0.905 · 0.982 |
| **six-head CNN, SGD, SVD-PGA** | 0.865 [0.849, 0.880] | 0.920 [0.907, 0.932] | 0.967 [0.961, 0.972] | 0.570 · 0.631 | 0.885 · 0.969 | 0.975 · 0.997 | 0.915 · 0.951 | 0.980 · 1.000 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.868 [0.851, 0.884] | 0.929 [0.918, 0.940] | 0.968 [0.963, 0.973] | 0.590 · 0.661 | 0.885 · 0.987 | 0.985 · 0.994 | 0.925 · 0.971 | 0.955 · 0.995 |
| **six-head CNN, SGD, UPGrad** | 0.892 [0.881, 0.903] | 0.968 [0.963, 0.973] | 0.987 [0.984, 0.989] | 0.565 · 0.671 | 0.980 · 0.997 | 0.974 · 0.998 | 0.950 · 0.987 | 0.990 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.607 [0.592, 0.622] | 0.497 [0.469, 0.531] | 0.678 [0.663, 0.693] | 0.635 · 0.553 | 0.709 · 0.644 | 0.468 · 0.376 | 0.550 · 0.279 | 0.687 · 0.476 |
| **six-head CNN, SGD, MGDA** | 0.594 [0.571, 0.617] | 0.409 [0.389, 0.442] | 0.638 [0.616, 0.662] | 0.443 · 0.361 | 0.662 · 0.537 | 0.558 · 0.447 | 0.537 · 0.265 | 0.695 · 0.442 |
| **six-head CNN, SGD, MGDA-GN** | 0.609 [0.593, 0.625] | 0.425 [0.411, 0.446] | 0.627 [0.615, 0.640] | 0.521 · 0.471 | 0.666 · 0.572 | 0.549 · 0.448 | 0.544 · 0.213 | 0.704 · 0.437 |
| **six-head CNN, SGD, MGDA-LN** | 0.609 [0.599, 0.618] | 0.466 [0.441, 0.500] | 0.681 [0.665, 0.697] | 0.652 · 0.559 | 0.713 · 0.566 | 0.500 · 0.473 | 0.529 · 0.249 | 0.708 · 0.381 |
| **six-head CNN, SGD, MGDA-LGN** | 0.606 [0.587, 0.623] | 0.463 [0.435, 0.502] | 0.667 [0.649, 0.685] | 0.597 · 0.525 | 0.709 · 0.578 | 0.495 · 0.480 | 0.523 · 0.244 | 0.674 · 0.461 |
| **six-head CNN, SGD, SVD-PGA** | 0.596 [0.572, 0.618] | 0.397 [0.377, 0.430] | 0.620 [0.598, 0.642] | 0.500 · 0.485 | 0.670 · 0.584 | 0.610 · 0.502 | 0.499 · 0.261 | 0.636 · 0.498 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.643 [0.624, 0.662] | 0.402 [0.385, 0.427] | 0.627 [0.611, 0.643] | 0.628 · 0.526 | 0.670 · 0.557 | 0.656 · 0.457 | 0.530 · 0.261 | 0.704 · 0.450 |
| **six-head CNN, SGD, UPGrad** | 0.668 [0.654, 0.681] | 0.514 [0.492, 0.538] | 0.696 [0.683, 0.709] | 0.670 · 0.605 | 0.701 · 0.639 | 0.708 · 0.604 | 0.565 · 0.261 | 0.680 · 0.424 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.478 · 0.499 | 0.442 · 0.532 | 0.482 · 0.115 |
| **six-head CNN, SGD, MGDA** | 0.471 · 0.422 | 0.485 · 0.499 | 0.494 · 0.131 |
| **six-head CNN, SGD, MGDA-GN** | 0.507 · 0.459 | 0.469 · 0.464 | 0.550 · 0.155 |
| **six-head CNN, SGD, MGDA-LN** | 0.516 · 0.453 | 0.410 · 0.497 | 0.498 · 0.124 |
| **six-head CNN, SGD, MGDA-LGN** | 0.481 · 0.466 | 0.460 · 0.498 | 0.490 · 0.128 |
| **six-head CNN, SGD, SVD-PGA** | 0.497 · 0.375 | 0.442 · 0.438 | 0.516 · 0.144 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.506 · 0.393 | 0.465 · 0.419 | 0.533 · 0.160 |
| **six-head CNN, SGD, UPGrad** | 0.511 · 0.515 | 0.538 · 0.565 | 0.496 · 0.134 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.688 [0.674, 0.701] | 0.483 [0.456, 0.517] | 0.753 [0.741, 0.764] | 0.735 · 0.547 | 0.799 · 0.631 | 0.511 · 0.374 | 0.639 · 0.263 | 0.765 · 0.464 |
| **six-head CNN, SGD, MGDA** | 0.667 [0.644, 0.690] | 0.369 [0.350, 0.397] | 0.709 [0.692, 0.728] | 0.528 · 0.285 | 0.744 · 0.520 | 0.623 · 0.444 | 0.599 · 0.255 | 0.778 · 0.438 |
| **six-head CNN, SGD, MGDA-GN** | 0.685 [0.669, 0.702] | 0.406 [0.392, 0.429] | 0.711 [0.701, 0.722] | 0.616 · 0.444 | 0.748 · 0.555 | 0.606 · 0.440 | 0.614 · 0.200 | 0.791 · 0.433 |
| **six-head CNN, SGD, MGDA-LN** | 0.655 [0.645, 0.665] | 0.437 [0.412, 0.471] | 0.736 [0.721, 0.749] | 0.733 · 0.535 | 0.798 · 0.555 | 0.500 · 0.468 | 0.625 · 0.234 | 0.673 · 0.376 |
| **six-head CNN, SGD, MGDA-LGN** | 0.671 [0.654, 0.688] | 0.434 [0.407, 0.471] | 0.719 [0.704, 0.734] | 0.668 · 0.493 | 0.758 · 0.560 | 0.538 · 0.456 | 0.600 · 0.230 | 0.760 · 0.450 |
| **six-head CNN, SGD, SVD-PGA** | 0.678 [0.656, 0.701] | 0.377 [0.357, 0.409] | 0.705 [0.688, 0.722] | 0.608 · 0.444 | 0.760 · 0.570 | 0.669 · 0.491 | 0.582 · 0.248 | 0.716 · 0.493 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.722 [0.705, 0.740] | 0.388 [0.370, 0.412] | 0.719 [0.706, 0.733] | 0.733 · 0.519 | 0.760 · 0.543 | 0.720 · 0.449 | 0.615 · 0.248 | 0.759 · 0.432 |
| **six-head CNN, SGD, UPGrad** | 0.741 [0.729, 0.753] | 0.504 [0.485, 0.528] | 0.772 [0.761, 0.781] | 0.761 · 0.604 | 0.791 · 0.632 | 0.733 · 0.586 | 0.645 · 0.248 | 0.757 · 0.420 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.478 · 0.499 | 0.496 · 0.004 | 0.442 · 0.532 | 0.482 · 0.115 |
| **six-head CNN, SGD, MGDA** | 0.471 · 0.422 | 0.452 · 0.004 | 0.485 · 0.499 | 0.494 · 0.131 |
| **six-head CNN, SGD, MGDA-GN** | 0.507 · 0.459 | 0.456 · 0.004 | 0.469 · 0.464 | 0.550 · 0.155 |
| **six-head CNN, SGD, MGDA-LN** | 0.516 · 0.453 | 0.418 · 0.004 | 0.410 · 0.497 | 0.498 · 0.124 |
| **six-head CNN, SGD, MGDA-LGN** | 0.481 · 0.466 | 0.454 · 0.005 | 0.460 · 0.498 | 0.490 · 0.128 |
| **six-head CNN, SGD, SVD-PGA** | 0.497 · 0.375 | 0.472 · 0.005 | 0.442 · 0.438 | 0.516 · 0.144 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.506 · 0.393 | 0.474 · 0.005 | 0.465 · 0.419 | 0.533 · 0.160 |
| **six-head CNN, SGD, UPGrad** | 0.511 · 0.515 | 0.498 · 0.007 | 0.538 · 0.565 | 0.496 · 0.134 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.702 [0.688, 0.716] | 0.851 [0.842, 0.860] | 0.756 [0.746, 0.766] | 0.688 · 0.863 | 0.678 · 0.869 | 0.779 · 0.917 | 0.658 · 0.781 | 0.727 · 0.873 |
| **six-head CNN, SGD, MGDA** | 0.692 [0.680, 0.704] | 0.837 [0.829, 0.847] | 0.753 [0.743, 0.764] | 0.648 · 0.841 | 0.684 · 0.849 | 0.759 · 0.901 | 0.656 · 0.766 | 0.720 · 0.873 |
| **six-head CNN, SGD, MGDA-GN** | 0.706 [0.695, 0.717] | 0.854 [0.846, 0.862] | 0.766 [0.756, 0.775] | 0.679 · 0.833 | 0.639 · 0.852 | 0.772 · 0.907 | 0.683 · 0.788 | 0.746 · 0.885 |
| **six-head CNN, SGD, MGDA-LN** | 0.683 [0.671, 0.694] | 0.835 [0.828, 0.842] | 0.752 [0.743, 0.760] | 0.639 · 0.819 | 0.684 · 0.855 | 0.736 · 0.910 | 0.667 · 0.778 | 0.722 · 0.872 |
| **six-head CNN, SGD, MGDA-LGN** | 0.714 [0.702, 0.726] | 0.862 [0.855, 0.870] | 0.774 [0.765, 0.784] | 0.681 · 0.825 | 0.684 · 0.870 | 0.777 · 0.916 | 0.681 · 0.795 | 0.744 · 0.881 |
| **six-head CNN, SGD, SVD-PGA** | 0.698 [0.685, 0.711] | 0.840 [0.831, 0.850] | 0.754 [0.742, 0.765] | 0.661 · 0.826 | 0.687 · 0.849 | 0.736 · 0.904 | 0.685 · 0.787 | 0.722 · 0.876 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.700 [0.691, 0.709] | 0.856 [0.848, 0.864] | 0.762 [0.752, 0.772] | 0.668 · 0.841 | 0.680 · 0.861 | 0.740 · 0.906 | 0.671 · 0.793 | 0.745 · 0.875 |
| **six-head CNN, SGD, UPGrad** | 0.698 [0.687, 0.709] | 0.848 [0.841, 0.855] | 0.748 [0.739, 0.758] | 0.667 · 0.846 | 0.684 · 0.859 | 0.737 · 0.901 | 0.665 · 0.787 | 0.745 · 0.873 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.487 · 0.515 | 0.498 · 0.965 | 0.531 · 0.441 | 0.529 · 0.664 |
| **six-head CNN, SGD, MGDA** | 0.483 · 0.561 | 0.496 · 0.952 | 0.527 · 0.423 | 0.494 · 0.665 |
| **six-head CNN, SGD, MGDA-GN** | 0.484 · 0.567 | 0.498 · 0.966 | 0.522 · 0.442 | 0.541 · 0.718 |
| **six-head CNN, SGD, MGDA-LN** | 0.488 · 0.531 | 0.586 · 0.946 | 0.511 · 0.458 | 0.467 · 0.680 |
| **six-head CNN, SGD, MGDA-LGN** | 0.498 · 0.536 | 0.494 · 0.972 | 0.545 · 0.516 | 0.537 · 0.710 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.549 | 0.547 · 0.946 | 0.530 · 0.413 | 0.513 · 0.699 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.504 · 0.584 | 0.492 · 0.974 | 0.522 · 0.412 | 0.488 · 0.690 |
| **six-head CNN, SGD, UPGrad** | 0.490 · 0.511 | 0.498 · 0.972 | 0.519 · 0.357 | 0.496 · 0.636 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.602 [0.585, 0.619] | 0.626 [0.608, 0.651] | 0.639 [0.624, 0.654] | 0.598 · 0.702 | 0.576 · 0.618 | 0.699 · 0.788 | 0.511 · 0.528 | 0.661 · 0.588 |
| **six-head CNN, SGD, MGDA** | 0.597 [0.583, 0.613] | 0.635 [0.619, 0.657] | 0.649 [0.633, 0.665] | 0.576 · 0.717 | 0.578 · 0.651 | 0.662 · 0.781 | 0.549 · 0.519 | 0.633 · 0.607 |
| **six-head CNN, SGD, MGDA-GN** | 0.607 [0.593, 0.622] | 0.666 [0.649, 0.687] | 0.664 [0.650, 0.678] | 0.598 · 0.751 | 0.546 · 0.604 | 0.691 · 0.777 | 0.544 · 0.575 | 0.644 · 0.641 |
| **six-head CNN, SGD, MGDA-LN** | 0.590 [0.576, 0.603] | 0.644 [0.626, 0.666] | 0.653 [0.641, 0.665] | 0.571 · 0.731 | 0.578 · 0.629 | 0.625 · 0.768 | 0.562 · 0.565 | 0.654 · 0.593 |
| **six-head CNN, SGD, MGDA-LGN** | 0.619 [0.604, 0.634] | 0.664 [0.646, 0.688] | 0.670 [0.655, 0.685] | 0.608 · 0.721 | 0.584 · 0.637 | 0.703 · 0.801 | 0.560 · 0.543 | 0.635 · 0.602 |
| **six-head CNN, SGD, SVD-PGA** | 0.600 [0.584, 0.617] | 0.647 [0.627, 0.673] | 0.646 [0.630, 0.663] | 0.590 · 0.725 | 0.584 · 0.637 | 0.630 · 0.777 | 0.567 · 0.571 | 0.632 · 0.612 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.603 [0.592, 0.614] | 0.650 [0.631, 0.675] | 0.654 [0.640, 0.668] | 0.598 · 0.739 | 0.578 · 0.633 | 0.636 · 0.772 | 0.562 · 0.566 | 0.645 · 0.613 |
| **six-head CNN, SGD, UPGrad** | 0.597 [0.583, 0.611] | 0.617 [0.601, 0.637] | 0.629 [0.615, 0.643] | 0.582 · 0.700 | 0.578 · 0.610 | 0.635 · 0.763 | 0.555 · 0.514 | 0.645 · 0.574 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.487 · 0.515 | 0.531 · 0.441 | 0.529 · 0.664 |
| **six-head CNN, SGD, MGDA** | 0.483 · 0.561 | 0.527 · 0.423 | 0.494 · 0.665 |
| **six-head CNN, SGD, MGDA-GN** | 0.484 · 0.567 | 0.522 · 0.442 | 0.541 · 0.718 |
| **six-head CNN, SGD, MGDA-LN** | 0.488 · 0.531 | 0.511 · 0.458 | 0.467 · 0.680 |
| **six-head CNN, SGD, MGDA-LGN** | 0.498 · 0.536 | 0.545 · 0.516 | 0.537 · 0.710 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.549 | 0.530 · 0.413 | 0.513 · 0.699 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.504 · 0.584 | 0.522 · 0.412 | 0.488 · 0.690 |
| **six-head CNN, SGD, UPGrad** | 0.490 · 0.511 | 0.519 · 0.357 | 0.496 · 0.636 |
