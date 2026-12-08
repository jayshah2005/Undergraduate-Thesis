# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.0001`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.899 [0.887, 0.910] | 0.940 [0.928, 0.950] | 0.973 [0.968, 0.978] | 0.590 · 0.620 | 0.975 · 0.990 | 0.995 · 1.000 | 0.960 · 0.979 | 0.975 · 0.999 |
| **six-head CNN, AdamW, MGDA** | 0.809 [0.792, 0.826] | 0.854 [0.838, 0.870] | 0.932 [0.924, 0.939] | 0.630 · 0.699 | 0.870 · 0.907 | 0.970 · 0.998 | 0.735 · 0.863 | 0.840 · 0.866 |
| **six-head CNN, AdamW, MGDA-GN** | 0.774 [0.757, 0.790] | 0.883 [0.866, 0.899] | 0.937 [0.929, 0.944] | 0.295 · 0.577 | 0.820 · 0.967 | 0.970 · 0.999 | 0.905 · 0.938 | 0.885 · 0.937 |
| **six-head CNN, AdamW, MGDA-LN** | 0.800 [0.784, 0.815] | 0.896 [0.880, 0.913] | 0.956 [0.948, 0.963] | 0.490 · 0.617 | 0.880 · 0.888 | 0.975 · 0.998 | 0.790 · 0.899 | 0.865 · 0.973 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.816 [0.801, 0.830] | 0.852 [0.835, 0.872] | 0.937 [0.928, 0.945] | 0.495 · 0.566 | 0.930 · 0.959 | 0.975 · 0.992 | 0.885 · 0.929 | 0.795 · 0.757 |
| **six-head CNN, AdamW, SVD-PGA** | 0.779 [0.762, 0.796] | 0.890 [0.877, 0.903] | 0.942 [0.934, 0.950] | 0.515 · 0.660 | 0.975 · 0.988 | 0.990 · 1.000 | 0.705 · 0.886 | 0.710 · 0.873 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.818 [0.803, 0.833] | 0.906 [0.893, 0.920] | 0.954 [0.946, 0.961] | 0.485 · 0.501 | 0.930 · 0.974 | 0.940 · 0.988 | 0.935 · 0.985 | 0.800 · 0.922 |
| **six-head CNN, AdamW, UPGrad** | 0.890 [0.877, 0.903] | 0.953 [0.943, 0.962] | 0.977 [0.973, 0.982] | 0.545 · 0.644 | 0.980 · 0.989 | 1.000 · 1.000 | 0.950 · 0.974 | 0.975 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.633 [0.618, 0.647] | 0.464 [0.443, 0.491] | 0.648 [0.632, 0.663] | 0.655 · 0.521 | 0.701 · 0.633 | 0.547 · 0.507 | 0.529 · 0.225 | 0.704 · 0.415 |
| **six-head CNN, AdamW, MGDA** | 0.554 [0.538, 0.570] | 0.445 [0.424, 0.472] | 0.602 [0.585, 0.618] | 0.504 · 0.446 | 0.701 · 0.643 | 0.484 · 0.414 | 0.542 · 0.214 | 0.554 · 0.397 |
| **six-head CNN, AdamW, MGDA-GN** | 0.616 [0.598, 0.633] | 0.466 [0.445, 0.490] | 0.641 [0.624, 0.657] | 0.699 · 0.591 | 0.662 · 0.624 | 0.553 · 0.526 | 0.513 · 0.242 | 0.675 · 0.380 |
| **six-head CNN, AdamW, MGDA-LN** | 0.616 [0.595, 0.636] | 0.468 [0.448, 0.493] | 0.655 [0.637, 0.672] | 0.628 · 0.558 | 0.606 · 0.586 | 0.516 · 0.505 | 0.525 · 0.263 | 0.680 · 0.419 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.600 [0.582, 0.618] | 0.452 [0.430, 0.477] | 0.629 [0.611, 0.647] | 0.536 · 0.566 | 0.686 · 0.650 | 0.509 · 0.453 | 0.566 · 0.227 | 0.688 · 0.426 |
| **six-head CNN, AdamW, SVD-PGA** | 0.634 [0.621, 0.648] | 0.508 [0.485, 0.534] | 0.691 [0.678, 0.703] | 0.684 · 0.581 | 0.695 · 0.634 | 0.589 · 0.561 | 0.555 · 0.209 | 0.677 · 0.417 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.638 [0.620, 0.656] | 0.508 [0.484, 0.541] | 0.698 [0.682, 0.714] | 0.589 · 0.556 | 0.701 · 0.640 | 0.540 · 0.456 | 0.554 · 0.256 | 0.698 · 0.426 |
| **six-head CNN, AdamW, UPGrad** | 0.645 [0.630, 0.659] | 0.484 [0.461, 0.512] | 0.663 [0.647, 0.678] | 0.651 · 0.548 | 0.693 · 0.637 | 0.638 · 0.460 | 0.520 · 0.271 | 0.704 · 0.399 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.531 · 0.458 | 0.424 · 0.518 | 0.489 · 0.113 |
| **six-head CNN, AdamW, MGDA** | 0.496 · 0.461 | 0.443 · 0.539 | 0.493 · 0.101 |
| **six-head CNN, AdamW, MGDA-GN** | 0.535 · 0.398 | 0.434 · 0.541 | 0.486 · 0.097 |
| **six-head CNN, AdamW, MGDA-LN** | 0.586 · 0.517 | 0.463 · 0.514 | 0.491 · 0.095 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.464 · 0.392 | 0.499 · 0.535 | 0.500 · 0.110 |
| **six-head CNN, AdamW, SVD-PGA** | 0.537 · 0.502 | 0.435 · 0.558 | 0.517 · 0.216 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.576 · 0.556 | 0.485 · 0.573 | 0.509 · 0.130 |
| **six-head CNN, AdamW, UPGrad** | 0.498 · 0.438 | 0.454 · 0.547 | 0.504 · 0.099 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.712 [0.698, 0.727] | 0.449 [0.428, 0.478] | 0.741 [0.729, 0.753] | 0.736 · 0.498 | 0.791 · 0.628 | 0.608 · 0.498 | 0.609 · 0.220 | 0.791 · 0.412 |
| **six-head CNN, AdamW, MGDA** | 0.611 [0.596, 0.623] | 0.402 [0.381, 0.430] | 0.673 [0.659, 0.685] | 0.499 · 0.378 | 0.778 · 0.631 | 0.489 · 0.412 | 0.633 · 0.213 | 0.656 · 0.392 |
| **six-head CNN, AdamW, MGDA-GN** | 0.661 [0.646, 0.677] | 0.446 [0.425, 0.470] | 0.722 [0.708, 0.735] | 0.783 · 0.590 | 0.751 · 0.616 | 0.570 · 0.518 | 0.613 · 0.240 | 0.613 · 0.350 |
| **six-head CNN, AdamW, MGDA-LN** | 0.655 [0.635, 0.674] | 0.431 [0.409, 0.455] | 0.706 [0.690, 0.721] | 0.687 · 0.523 | 0.626 · 0.572 | 0.528 · 0.499 | 0.565 · 0.242 | 0.757 · 0.409 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.684 [0.666, 0.702] | 0.439 [0.417, 0.464] | 0.725 [0.711, 0.739] | 0.678 · 0.560 | 0.775 · 0.641 | 0.528 · 0.385 | 0.651 · 0.223 | 0.777 · 0.425 |
| **six-head CNN, AdamW, SVD-PGA** | 0.677 [0.664, 0.690] | 0.384 [0.371, 0.403] | 0.716 [0.705, 0.728] | 0.772 · 0.575 | 0.787 · 0.629 | 0.605 · 0.555 | 0.506 · 0.113 | 0.759 · 0.410 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.702 [0.686, 0.718] | 0.497 [0.471, 0.528] | 0.774 [0.761, 0.785] | 0.724 · 0.556 | 0.780 · 0.630 | 0.573 · 0.452 | 0.601 · 0.252 | 0.748 · 0.417 |
| **six-head CNN, AdamW, UPGrad** | 0.721 [0.706, 0.735] | 0.470 [0.446, 0.497] | 0.748 [0.735, 0.760] | 0.740 · 0.528 | 0.783 · 0.637 | 0.711 · 0.456 | 0.613 · 0.262 | 0.737 · 0.389 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.531 · 0.458 | 0.488 · 0.005 | 0.424 · 0.518 | 0.489 · 0.113 |
| **six-head CNN, AdamW, MGDA** | 0.496 · 0.461 | 0.386 · 0.005 | 0.443 · 0.539 | 0.493 · 0.101 |
| **six-head CNN, AdamW, MGDA-GN** | 0.535 · 0.398 | 0.402 · 0.004 | 0.434 · 0.541 | 0.486 · 0.097 |
| **six-head CNN, AdamW, MGDA-LN** | 0.586 · 0.517 | 0.414 · 0.004 | 0.463 · 0.514 | 0.491 · 0.095 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.464 · 0.392 | 0.966 · 0.333 | 0.499 · 0.535 | 0.500 · 0.110 |
| **six-head CNN, AdamW, SVD-PGA** | 0.537 · 0.502 | 0.400 · 0.004 | 0.435 · 0.558 | 0.517 · 0.216 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.576 · 0.556 | 0.474 · 0.005 | 0.485 · 0.573 | 0.509 · 0.130 |
| **six-head CNN, AdamW, UPGrad** | 0.498 · 0.438 | 0.456 · 0.004 | 0.454 · 0.547 | 0.504 · 0.099 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.690 [0.674, 0.706] | 0.843 [0.833, 0.852] | 0.753 [0.740, 0.766] | 0.591 · 0.875 | 0.714 · 0.880 | 0.769 · 0.905 | 0.694 · 0.789 | 0.658 · 0.825 |
| **six-head CNN, AdamW, MGDA** | 0.675 [0.661, 0.688] | 0.828 [0.818, 0.839] | 0.740 [0.726, 0.752] | 0.607 · 0.841 | 0.684 · 0.847 | 0.768 · 0.913 | 0.590 · 0.752 | 0.705 · 0.853 |
| **six-head CNN, AdamW, MGDA-GN** | 0.654 [0.639, 0.669] | 0.838 [0.829, 0.848] | 0.730 [0.718, 0.742] | 0.581 · 0.807 | 0.701 · 0.868 | 0.664 · 0.907 | 0.675 · 0.772 | 0.641 · 0.828 |
| **six-head CNN, AdamW, MGDA-LN** | 0.691 [0.675, 0.706] | 0.833 [0.824, 0.842] | 0.749 [0.736, 0.762] | 0.595 · 0.873 | 0.680 · 0.858 | 0.755 · 0.909 | 0.617 · 0.743 | 0.744 · 0.860 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.696 [0.680, 0.712] | 0.832 [0.816, 0.847] | 0.754 [0.739, 0.770] | 0.625 · 0.859 | 0.680 · 0.865 | 0.775 · 0.900 | 0.667 · 0.757 | 0.725 · 0.830 |
| **six-head CNN, AdamW, SVD-PGA** | 0.690 [0.675, 0.705] | 0.829 [0.815, 0.844] | 0.743 [0.729, 0.757] | 0.657 · 0.869 | 0.677 · 0.833 | 0.749 · 0.913 | 0.660 · 0.797 | 0.710 · 0.771 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.668 [0.655, 0.679] | 0.830 [0.823, 0.838] | 0.728 [0.717, 0.737] | 0.664 · 0.844 | 0.687 · 0.859 | 0.745 · 0.914 | 0.673 · 0.800 | 0.650 · 0.873 |
| **six-head CNN, AdamW, UPGrad** | 0.699 [0.688, 0.709] | 0.848 [0.839, 0.856] | 0.753 [0.744, 0.762] | 0.674 · 0.858 | 0.681 · 0.863 | 0.772 · 0.909 | 0.662 · 0.765 | 0.726 · 0.871 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.523 · 0.613 | 0.556 · 0.946 | 0.505 · 0.352 | 0.558 · 0.680 |
| **six-head CNN, AdamW, MGDA** | 0.486 · 0.528 | 0.485 · 0.944 | 0.523 · 0.408 | 0.517 · 0.665 |
| **six-head CNN, AdamW, MGDA-GN** | 0.525 · 0.570 | 0.553 · 0.979 | 0.475 · 0.334 | 0.438 · 0.623 |
| **six-head CNN, AdamW, MGDA-LN** | 0.529 · 0.594 | 0.494 · 0.941 | 0.533 · 0.431 | 0.527 · 0.673 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.520 · 0.562 | 0.496 · 0.941 | 0.550 · 0.435 | 0.491 · 0.684 |
| **six-head CNN, AdamW, SVD-PGA** | 0.481 · 0.533 | 0.601 · 0.969 | 0.513 · 0.390 | 0.526 · 0.695 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.475 · 0.543 | 0.498 · 0.962 | 0.484 · 0.357 | 0.472 · 0.697 |
| **six-head CNN, AdamW, UPGrad** | 0.491 · 0.537 | 0.496 · 0.958 | 0.508 · 0.347 | 0.503 · 0.665 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.612 [0.593, 0.631] | 0.610 [0.587, 0.639] | 0.631 [0.611, 0.651] | 0.562 · 0.704 | 0.569 · 0.654 | 0.690 · 0.744 | 0.588 · 0.586 | 0.620 · 0.477 |
| **six-head CNN, AdamW, MGDA** | 0.599 [0.584, 0.615] | 0.618 [0.598, 0.645] | 0.628 [0.611, 0.645] | 0.582 · 0.697 | 0.578 · 0.633 | 0.685 · 0.760 | 0.475 · 0.504 | 0.646 · 0.584 |
| **six-head CNN, AdamW, MGDA-GN** | 0.550 [0.532, 0.568] | 0.578 [0.561, 0.604] | 0.597 [0.581, 0.614] | 0.523 · 0.642 | 0.586 · 0.607 | 0.497 · 0.742 | 0.576 · 0.532 | 0.556 · 0.472 |
| **six-head CNN, AdamW, MGDA-LN** | 0.604 [0.585, 0.622] | 0.625 [0.603, 0.653] | 0.640 [0.620, 0.660] | 0.573 · 0.726 | 0.571 · 0.611 | 0.656 · 0.778 | 0.473 · 0.461 | 0.650 · 0.636 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.610 [0.589, 0.631] | 0.634 [0.607, 0.665] | 0.650 [0.627, 0.670] | 0.561 · 0.693 | 0.571 · 0.634 | 0.712 · 0.764 | 0.562 · 0.545 | 0.629 · 0.590 |
| **six-head CNN, AdamW, SVD-PGA** | 0.586 [0.568, 0.604] | 0.627 [0.604, 0.654] | 0.636 [0.618, 0.655] | 0.580 · 0.699 | 0.568 · 0.626 | 0.646 · 0.743 | 0.503 · 0.524 | 0.642 · 0.629 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.563 [0.548, 0.578] | 0.611 [0.593, 0.631] | 0.606 [0.592, 0.620] | 0.532 · 0.686 | 0.579 · 0.632 | 0.647 · 0.770 | 0.576 · 0.568 | 0.605 · 0.657 |
| **six-head CNN, AdamW, UPGrad** | 0.603 [0.591, 0.616] | 0.629 [0.610, 0.653] | 0.632 [0.619, 0.645] | 0.584 · 0.720 | 0.577 · 0.607 | 0.692 · 0.754 | 0.555 · 0.537 | 0.639 · 0.598 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.523 · 0.613 | 0.505 · 0.352 | 0.558 · 0.680 |
| **six-head CNN, AdamW, MGDA** | 0.486 · 0.528 | 0.523 · 0.408 | 0.517 · 0.665 |
| **six-head CNN, AdamW, MGDA-GN** | 0.525 · 0.570 | 0.475 · 0.334 | 0.438 · 0.623 |
| **six-head CNN, AdamW, MGDA-LN** | 0.529 · 0.594 | 0.533 · 0.431 | 0.527 · 0.673 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.520 · 0.562 | 0.550 · 0.435 | 0.491 · 0.684 |
| **six-head CNN, AdamW, SVD-PGA** | 0.481 · 0.533 | 0.513 · 0.390 | 0.526 · 0.695 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.475 · 0.543 | 0.484 · 0.357 | 0.472 · 0.697 |
| **six-head CNN, AdamW, UPGrad** | 0.491 · 0.537 | 0.508 · 0.347 | 0.503 · 0.665 |
