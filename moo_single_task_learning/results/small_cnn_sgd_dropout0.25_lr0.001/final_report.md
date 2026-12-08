# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.897 [0.883, 0.911] | 0.962 [0.956, 0.969] | 0.982 [0.979, 0.985] | 0.595 · 0.637 | 0.970 · 0.998 | 0.990 · 0.999 | 0.970 · 0.988 | 0.960 · 1.000 |
| **six-head CNN, SGD, MGDA** | 0.867 [0.853, 0.881] | 0.937 [0.925, 0.946] | 0.971 [0.965, 0.976] | 0.560 · 0.622 | 0.900 · 0.983 | 0.970 · 0.993 | 0.935 · 0.968 | 0.970 · 0.997 |
| **six-head CNN, SGD, MGDA-GN** | 0.885 [0.869, 0.900] | 0.953 [0.945, 0.961] | 0.978 [0.973, 0.982] | 0.625 · 0.666 | 0.910 · 0.982 | 0.995 · 0.999 | 0.925 · 0.969 | 0.970 · 0.999 |
| **six-head CNN, SGD, MGDA-LN** | 0.875 [0.857, 0.891] | 0.936 [0.924, 0.946] | 0.972 [0.966, 0.977] | 0.675 · 0.688 | 0.935 · 0.985 | 0.970 · 0.991 | 0.895 · 0.975 | 0.900 · 0.998 |
| **six-head CNN, SGD, MGDA-LGN** | 0.873 [0.857, 0.888] | 0.942 [0.933, 0.951] | 0.974 [0.969, 0.978] | 0.600 · 0.649 | 0.900 · 0.987 | 0.995 · 1.000 | 0.910 · 0.973 | 0.960 · 0.981 |
| **six-head CNN, SGD, SVD-PGA** | 0.880 [0.864, 0.896] | 0.929 [0.918, 0.939] | 0.968 [0.963, 0.973] | 0.650 · 0.681 | 0.915 · 0.986 | 0.995 · 0.998 | 0.940 · 0.976 | 0.900 · 0.983 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.862 [0.845, 0.877] | 0.922 [0.909, 0.934] | 0.964 [0.957, 0.970] | 0.630 · 0.665 | 0.900 · 0.986 | 0.990 · 1.000 | 0.930 · 0.966 | 0.860 · 0.982 |
| **six-head CNN, SGD, UPGrad** | 0.892 [0.879, 0.905] | 0.956 [0.950, 0.962] | 0.980 [0.977, 0.983] | 0.595 · 0.622 | 0.920 · 0.991 | 0.990 · 1.000 | 0.980 · 0.994 | 0.975 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.651 [0.632, 0.670] | 0.494 [0.473, 0.524] | 0.684 [0.668, 0.698] | 0.682 · 0.560 | 0.701 · 0.660 | 0.551 · 0.475 | 0.599 · 0.232 | 0.718 · 0.444 |
| **six-head CNN, SGD, MGDA** | 0.577 [0.556, 0.597] | 0.363 [0.347, 0.386] | 0.578 [0.561, 0.596] | 0.440 · 0.353 | 0.678 · 0.588 | 0.542 · 0.488 | 0.536 · 0.232 | 0.690 · 0.449 |
| **six-head CNN, SGD, MGDA-GN** | 0.635 [0.615, 0.654] | 0.401 [0.379, 0.434] | 0.619 [0.597, 0.641] | 0.563 · 0.473 | 0.678 · 0.588 | 0.663 · 0.503 | 0.523 · 0.278 | 0.686 · 0.449 |
| **six-head CNN, SGD, MGDA-LN** | 0.639 [0.616, 0.662] | 0.470 [0.445, 0.503] | 0.665 [0.647, 0.685] | 0.639 · 0.505 | 0.646 · 0.627 | 0.638 · 0.548 | 0.547 · 0.225 | 0.708 · 0.439 |
| **six-head CNN, SGD, MGDA-LGN** | 0.627 [0.608, 0.644] | 0.435 [0.413, 0.464] | 0.643 [0.620, 0.664] | 0.497 · 0.499 | 0.687 · 0.598 | 0.706 · 0.517 | 0.508 · 0.285 | 0.659 · 0.478 |
| **six-head CNN, SGD, SVD-PGA** | 0.619 [0.597, 0.639] | 0.374 [0.356, 0.400] | 0.593 [0.573, 0.613] | 0.475 · 0.420 | 0.664 · 0.591 | 0.704 · 0.459 | 0.515 · 0.290 | 0.679 · 0.414 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.591 [0.572, 0.609] | 0.397 [0.375, 0.430] | 0.608 [0.587, 0.630] | 0.469 · 0.424 | 0.577 · 0.590 | 0.667 · 0.504 | 0.528 · 0.276 | 0.711 · 0.459 |
| **six-head CNN, SGD, UPGrad** | 0.620 [0.608, 0.631] | 0.478 [0.458, 0.505] | 0.662 [0.651, 0.674] | 0.669 · 0.557 | 0.701 · 0.635 | 0.491 · 0.445 | 0.556 · 0.268 | 0.704 · 0.443 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.589 · 0.505 | 0.470 · 0.522 | 0.498 · 0.109 |
| **six-head CNN, SGD, MGDA** | 0.506 · 0.383 | 0.423 · 0.412 | 0.526 · 0.109 |
| **six-head CNN, SGD, MGDA-GN** | 0.500 · 0.363 | 0.495 · 0.443 | 0.523 · 0.177 |
| **six-head CNN, SGD, MGDA-LN** | 0.540 · 0.425 | 0.473 · 0.516 | 0.484 · 0.097 |
| **six-head CNN, SGD, MGDA-LGN** | 0.499 · 0.450 | 0.489 · 0.472 | 0.543 · 0.188 |
| **six-head CNN, SGD, SVD-PGA** | 0.497 · 0.337 | 0.491 · 0.456 | 0.543 · 0.120 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.511 · 0.363 | 0.455 · 0.461 | 0.543 · 0.118 |
| **six-head CNN, SGD, UPGrad** | 0.528 · 0.449 | 0.427 · 0.533 | 0.510 · 0.121 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.690 [0.673, 0.707] | 0.464 [0.445, 0.494] | 0.744 [0.732, 0.755] | 0.754 · 0.558 | 0.791 · 0.653 | 0.571 · 0.468 | 0.658 · 0.224 | 0.679 · 0.407 |
| **six-head CNN, SGD, MGDA** | 0.641 [0.621, 0.661] | 0.319 [0.308, 0.339] | 0.660 [0.646, 0.674] | 0.449 · 0.251 | 0.767 · 0.575 | 0.604 · 0.483 | 0.624 · 0.221 | 0.757 · 0.447 |
| **six-head CNN, SGD, MGDA-GN** | 0.720 [0.701, 0.738] | 0.390 [0.367, 0.422] | 0.716 [0.701, 0.732] | 0.681 · 0.457 | 0.760 · 0.571 | 0.730 · 0.494 | 0.600 · 0.266 | 0.772 · 0.445 |
| **six-head CNN, SGD, MGDA-LN** | 0.696 [0.675, 0.718] | 0.451 [0.426, 0.485] | 0.740 [0.724, 0.754] | 0.672 · 0.451 | 0.715 · 0.612 | 0.669 · 0.543 | 0.611 · 0.212 | 0.791 · 0.436 |
| **six-head CNN, SGD, MGDA-LGN** | 0.698 [0.678, 0.716] | 0.414 [0.393, 0.444] | 0.722 [0.704, 0.740] | 0.600 · 0.458 | 0.719 · 0.554 | 0.776 · 0.508 | 0.583 · 0.271 | 0.739 · 0.474 |
| **six-head CNN, SGD, SVD-PGA** | 0.682 [0.661, 0.702] | 0.329 [0.315, 0.354] | 0.669 [0.654, 0.685] | 0.489 · 0.280 | 0.726 · 0.561 | 0.777 · 0.455 | 0.594 · 0.276 | 0.764 · 0.410 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.648 [0.630, 0.665] | 0.357 [0.337, 0.388] | 0.681 [0.665, 0.696] | 0.476 · 0.294 | 0.623 · 0.567 | 0.735 · 0.495 | 0.603 · 0.262 | 0.793 · 0.455 |
| **six-head CNN, SGD, UPGrad** | 0.693 [0.682, 0.703] | 0.466 [0.445, 0.492] | 0.745 [0.736, 0.754] | 0.762 · 0.551 | 0.791 · 0.620 | 0.500 · 0.438 | 0.639 · 0.257 | 0.791 · 0.439 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.589 · 0.505 | 0.422 · 0.005 | 0.470 · 0.522 | 0.498 · 0.109 |
| **six-head CNN, SGD, MGDA** | 0.506 · 0.383 | 0.428 · 0.006 | 0.423 · 0.412 | 0.526 · 0.109 |
| **six-head CNN, SGD, MGDA-GN** | 0.500 · 0.363 | 0.486 · 0.006 | 0.495 · 0.443 | 0.523 · 0.177 |
| **six-head CNN, SGD, MGDA-LN** | 0.540 · 0.425 | 0.458 · 0.006 | 0.473 · 0.516 | 0.484 · 0.097 |
| **six-head CNN, SGD, MGDA-LGN** | 0.499 · 0.450 | 0.426 · 0.005 | 0.489 · 0.472 | 0.543 · 0.188 |
| **six-head CNN, SGD, SVD-PGA** | 0.497 · 0.337 | 0.410 · 0.005 | 0.491 · 0.456 | 0.543 · 0.120 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.511 · 0.363 | 0.410 · 0.005 | 0.455 · 0.461 | 0.543 · 0.118 |
| **six-head CNN, SGD, UPGrad** | 0.528 · 0.449 | 0.496 · 0.005 | 0.427 · 0.533 | 0.510 · 0.121 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.684 [0.670, 0.698] | 0.850 [0.843, 0.858] | 0.764 [0.754, 0.773] | 0.636 · 0.871 | 0.694 · 0.872 | 0.731 · 0.919 | 0.679 · 0.776 | 0.711 · 0.876 |
| **six-head CNN, SGD, MGDA** | 0.680 [0.666, 0.693] | 0.840 [0.833, 0.847] | 0.748 [0.738, 0.758] | 0.638 · 0.853 | 0.688 · 0.851 | 0.699 · 0.886 | 0.667 · 0.796 | 0.733 · 0.882 |
| **six-head CNN, SGD, MGDA-GN** | 0.684 [0.674, 0.693] | 0.843 [0.837, 0.849] | 0.754 [0.745, 0.763] | 0.610 · 0.866 | 0.679 · 0.858 | 0.772 · 0.909 | 0.658 · 0.800 | 0.747 · 0.884 |
| **six-head CNN, SGD, MGDA-LN** | 0.690 [0.676, 0.704] | 0.849 [0.838, 0.861] | 0.764 [0.751, 0.777] | 0.677 · 0.827 | 0.672 · 0.863 | 0.734 · 0.901 | 0.671 · 0.784 | 0.702 · 0.882 |
| **six-head CNN, SGD, MGDA-LGN** | 0.695 [0.683, 0.707] | 0.853 [0.844, 0.861] | 0.766 [0.755, 0.776] | 0.671 · 0.813 | 0.680 · 0.868 | 0.723 · 0.902 | 0.671 · 0.801 | 0.736 · 0.883 |
| **six-head CNN, SGD, SVD-PGA** | 0.672 [0.659, 0.685] | 0.838 [0.832, 0.845] | 0.748 [0.739, 0.757] | 0.628 · 0.857 | 0.683 · 0.848 | 0.753 · 0.911 | 0.662 · 0.802 | 0.687 · 0.885 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.666 [0.653, 0.680] | 0.837 [0.831, 0.844] | 0.749 [0.740, 0.758] | 0.607 · 0.865 | 0.628 · 0.846 | 0.772 · 0.907 | 0.665 · 0.798 | 0.717 · 0.882 |
| **six-head CNN, SGD, UPGrad** | 0.701 [0.689, 0.713] | 0.839 [0.829, 0.850] | 0.751 [0.740, 0.763] | 0.663 · 0.827 | 0.683 · 0.828 | 0.749 · 0.912 | 0.681 · 0.799 | 0.731 · 0.848 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.477 · 0.541 | 0.494 · 0.947 | 0.511 · 0.409 | 0.477 · 0.690 |
| **six-head CNN, SGD, MGDA** | 0.490 · 0.569 | 0.539 · 0.960 | 0.513 · 0.399 | 0.453 · 0.659 |
| **six-head CNN, SGD, MGDA-GN** | 0.502 · 0.551 | 0.578 · 0.963 | 0.506 · 0.444 | 0.467 · 0.674 |
| **six-head CNN, SGD, MGDA-LN** | 0.476 · 0.557 | 0.537 · 0.961 | 0.530 · 0.479 | 0.507 · 0.721 |
| **six-head CNN, SGD, MGDA-LGN** | 0.500 · 0.550 | 0.498 · 0.965 | 0.533 · 0.459 | 0.478 · 0.707 |
| **six-head CNN, SGD, SVD-PGA** | 0.468 · 0.536 | 0.588 · 0.963 | 0.511 · 0.452 | 0.456 · 0.654 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.477 · 0.542 | 0.520 · 0.959 | 0.500 · 0.457 | 0.476 · 0.655 |
| **six-head CNN, SGD, UPGrad** | 0.499 · 0.556 | 0.551 · 0.961 | 0.505 · 0.388 | 0.519 · 0.688 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.577 [0.560, 0.593] | 0.644 [0.621, 0.669] | 0.649 [0.635, 0.663] | 0.532 · 0.730 | 0.586 · 0.617 | 0.608 · 0.805 | 0.575 · 0.563 | 0.630 · 0.605 |
| **six-head CNN, SGD, MGDA** | 0.571 [0.553, 0.587] | 0.630 [0.615, 0.651] | 0.641 [0.625, 0.656] | 0.546 · 0.721 | 0.584 · 0.612 | 0.578 · 0.725 | 0.547 · 0.564 | 0.633 · 0.636 |
| **six-head CNN, SGD, MGDA-GN** | 0.583 [0.572, 0.593] | 0.641 [0.624, 0.664] | 0.652 [0.638, 0.665] | 0.514 · 0.713 | 0.571 · 0.661 | 0.691 · 0.793 | 0.549 · 0.571 | 0.654 · 0.636 |
| **six-head CNN, SGD, MGDA-LN** | 0.594 [0.577, 0.610] | 0.664 [0.641, 0.692] | 0.665 [0.647, 0.681] | 0.597 · 0.710 | 0.590 · 0.701 | 0.634 · 0.749 | 0.561 · 0.564 | 0.593 · 0.649 |
| **six-head CNN, SGD, MGDA-LGN** | 0.596 [0.581, 0.611] | 0.656 [0.639, 0.678] | 0.657 [0.641, 0.672] | 0.595 · 0.728 | 0.578 · 0.648 | 0.601 · 0.754 | 0.562 · 0.568 | 0.652 · 0.616 |
| **six-head CNN, SGD, SVD-PGA** | 0.571 [0.556, 0.586] | 0.629 [0.612, 0.650] | 0.645 [0.632, 0.658] | 0.528 · 0.722 | 0.578 · 0.614 | 0.660 · 0.802 | 0.555 · 0.561 | 0.606 · 0.651 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.575 [0.560, 0.592] | 0.629 [0.614, 0.650] | 0.647 [0.634, 0.659] | 0.514 · 0.711 | 0.559 · 0.614 | 0.691 · 0.788 | 0.555 · 0.569 | 0.636 · 0.636 |
| **six-head CNN, SGD, UPGrad** | 0.595 [0.582, 0.609] | 0.643 [0.625, 0.666] | 0.646 [0.630, 0.661] | 0.584 · 0.734 | 0.571 · 0.650 | 0.629 · 0.789 | 0.560 · 0.556 | 0.635 · 0.559 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.477 · 0.541 | 0.511 · 0.409 | 0.477 · 0.690 |
| **six-head CNN, SGD, MGDA** | 0.490 · 0.569 | 0.513 · 0.399 | 0.453 · 0.659 |
| **six-head CNN, SGD, MGDA-GN** | 0.502 · 0.551 | 0.506 · 0.444 | 0.467 · 0.674 |
| **six-head CNN, SGD, MGDA-LN** | 0.476 · 0.557 | 0.530 · 0.479 | 0.507 · 0.721 |
| **six-head CNN, SGD, MGDA-LGN** | 0.500 · 0.550 | 0.533 · 0.459 | 0.478 · 0.707 |
| **six-head CNN, SGD, SVD-PGA** | 0.468 · 0.536 | 0.511 · 0.452 | 0.456 · 0.654 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.477 · 0.542 | 0.500 · 0.457 | 0.476 · 0.655 |
| **six-head CNN, SGD, UPGrad** | 0.499 · 0.556 | 0.505 · 0.388 | 0.519 · 0.688 |
