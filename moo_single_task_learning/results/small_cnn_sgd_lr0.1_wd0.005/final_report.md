# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.1_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.559 [0.544, 0.575] | 0.637 [0.624, 0.654] | 0.804 [0.794, 0.814] | 0.555 · 0.776 | 0.715 · 0.828 | 0.480 · 0.495 | 0.690 · 0.755 | 0.350 · 0.767 |
| **six-head CNN, SGD, MGDA** | 0.834 [0.815, 0.851] | 0.900 [0.884, 0.914] | 0.958 [0.951, 0.964] | 0.725 · 0.796 | 0.900 · 0.947 | 0.885 · 0.949 | 0.810 · 0.904 | 0.850 · 0.977 |
| **six-head CNN, SGD, MGDA-GN** | 0.727 [0.711, 0.742] | 0.725 [0.709, 0.746] | 0.857 [0.847, 0.867] | 0.490 · 0.586 | 0.905 · 0.963 | 0.990 · 0.993 | 0.760 · 0.925 | 0.490 · 0.731 |
| **six-head CNN, SGD, MGDA-LN** | 0.793 [0.775, 0.811] | 0.862 [0.844, 0.879] | 0.932 [0.924, 0.940] | 0.620 · 0.780 | 0.805 · 0.863 | 0.960 · 0.993 | 0.845 · 0.939 | 0.735 · 0.843 |
| **six-head CNN, SGD, MGDA-LGN** | 0.744 [0.726, 0.763] | 0.774 [0.760, 0.791] | 0.889 [0.880, 0.898] | 0.440 · 0.592 | 0.775 · 0.818 | 0.980 · 0.994 | 0.765 · 0.879 | 0.760 · 0.865 |
| **six-head CNN, SGD, SVD-PGA** | 0.796 [0.776, 0.815] | 0.834 [0.821, 0.850] | 0.935 [0.927, 0.942] | 0.650 · 0.708 | 0.885 · 0.950 | 0.970 · 0.997 | 0.755 · 0.870 | 0.720 · 0.878 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.793 [0.773, 0.813] | 0.838 [0.817, 0.859] | 0.928 [0.918, 0.936] | 0.620 · 0.634 | 0.765 · 0.858 | 0.925 · 0.974 | 0.835 · 0.945 | 0.820 · 0.925 |
| **six-head CNN, SGD, UPGrad** | 0.774 [0.756, 0.792] | 0.838 [0.824, 0.852] | 0.924 [0.918, 0.931] | 0.700 · 0.779 | 0.830 · 0.944 | 0.905 · 0.996 | 0.895 · 0.978 | 0.540 · 0.837 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.550 [0.542, 0.558] | 0.391 [0.370, 0.419] | 0.562 [0.548, 0.577] | 0.500 · 0.451 | 0.500 · 0.578 | 0.500 · 0.378 | 0.559 · 0.251 | 0.500 · 0.297 |
| **six-head CNN, SGD, MGDA** | 0.578 [0.563, 0.593] | 0.449 [0.432, 0.475] | 0.630 [0.618, 0.642] | 0.626 · 0.503 | 0.593 · 0.597 | 0.500 · 0.462 | 0.515 · 0.216 | 0.632 · 0.411 |
| **six-head CNN, SGD, MGDA-GN** | 0.555 [0.540, 0.570] | 0.464 [0.437, 0.494] | 0.633 [0.613, 0.652] | 0.488 · 0.498 | 0.686 · 0.627 | 0.500 · 0.496 | 0.529 · 0.291 | 0.582 · 0.347 |
| **six-head CNN, SGD, MGDA-LN** | 0.573 [0.557, 0.590] | 0.480 [0.458, 0.508] | 0.633 [0.617, 0.649] | 0.528 · 0.499 | 0.709 · 0.646 | 0.493 · 0.483 | 0.515 · 0.235 | 0.499 · 0.401 |
| **six-head CNN, SGD, MGDA-LGN** | 0.626 [0.611, 0.640] | 0.503 [0.484, 0.524] | 0.662 [0.647, 0.676] | 0.593 · 0.566 | 0.711 · 0.648 | 0.500 · 0.525 | 0.497 · 0.230 | 0.594 · 0.422 |
| **six-head CNN, SGD, SVD-PGA** | 0.617 [0.601, 0.631] | 0.456 [0.438, 0.482] | 0.638 [0.625, 0.651] | 0.681 · 0.549 | 0.695 · 0.621 | 0.509 · 0.528 | 0.540 · 0.211 | 0.612 · 0.430 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.569 [0.555, 0.584] | 0.463 [0.437, 0.491] | 0.609 [0.593, 0.627] | 0.511 · 0.504 | 0.678 · 0.630 | 0.516 · 0.486 | 0.559 · 0.207 | 0.536 · 0.394 |
| **six-head CNN, SGD, UPGrad** | 0.599 [0.581, 0.618] | 0.479 [0.454, 0.510] | 0.646 [0.630, 0.661] | 0.516 · 0.551 | 0.717 · 0.614 | 0.512 · 0.475 | 0.555 · 0.286 | 0.608 · 0.396 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.601 · 0.471 | 0.513 · 0.513 | 0.487 · 0.091 |
| **six-head CNN, SGD, MGDA** | 0.453 · 0.511 | 0.522 · 0.490 | 0.532 · 0.122 |
| **six-head CNN, SGD, MGDA-GN** | 0.495 · 0.435 | 0.421 · 0.526 | 0.503 · 0.109 |
| **six-head CNN, SGD, MGDA-LN** | 0.495 · 0.542 | 0.530 · 0.563 | 0.498 · 0.124 |
| **six-head CNN, SGD, MGDA-LGN** | 0.595 · 0.521 | 0.535 · 0.567 | 0.511 · 0.136 |
| **six-head CNN, SGD, SVD-PGA** | 0.499 · 0.442 | 0.527 · 0.506 | 0.473 · 0.093 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.506 · 0.407 | 0.512 · 0.567 | 0.478 · 0.099 |
| **six-head CNN, SGD, UPGrad** | 0.494 · 0.513 | 0.520 · 0.538 | 0.528 · 0.147 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.548 [0.541, 0.554] | 0.319 [0.297, 0.347] | 0.581 [0.567, 0.593] | 0.500 · 0.371 | 0.500 · 0.546 | 0.500 · 0.288 | 0.578 · 0.251 | 0.500 · 0.222 |
| **six-head CNN, SGD, MGDA** | 0.621 [0.607, 0.636] | 0.414 [0.396, 0.440] | 0.695 [0.684, 0.706] | 0.673 · 0.478 | 0.630 · 0.578 | 0.500 · 0.459 | 0.562 · 0.212 | 0.713 · 0.408 |
| **six-head CNN, SGD, MGDA-GN** | 0.637 [0.621, 0.651] | 0.441 [0.413, 0.470] | 0.708 [0.691, 0.723] | 0.637 · 0.478 | 0.746 · 0.608 | 0.500 · 0.490 | 0.625 · 0.285 | 0.683 · 0.344 |
| **six-head CNN, SGD, MGDA-LN** | 0.626 [0.609, 0.642] | 0.439 [0.415, 0.468] | 0.699 [0.685, 0.713] | 0.593 · 0.455 | 0.758 · 0.613 | 0.498 · 0.480 | 0.562 · 0.226 | 0.605 · 0.400 |
| **six-head CNN, SGD, MGDA-LGN** | 0.607 [0.592, 0.621] | 0.430 [0.410, 0.453] | 0.671 [0.656, 0.684] | 0.555 · 0.537 | 0.658 · 0.587 | 0.500 · 0.519 | 0.463 · 0.136 | 0.644 · 0.417 |
| **six-head CNN, SGD, SVD-PGA** | 0.667 [0.652, 0.681] | 0.426 [0.406, 0.452] | 0.695 [0.682, 0.707] | 0.742 · 0.513 | 0.780 · 0.615 | 0.509 · 0.524 | 0.596 · 0.202 | 0.666 · 0.415 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.636 [0.622, 0.649] | 0.439 [0.411, 0.467] | 0.686 [0.672, 0.699] | 0.562 · 0.482 | 0.756 · 0.624 | 0.519 · 0.479 | 0.620 · 0.195 | 0.681 · 0.394 |
| **six-head CNN, SGD, UPGrad** | 0.660 [0.642, 0.678] | 0.456 [0.431, 0.488] | 0.714 [0.701, 0.727] | 0.619 · 0.544 | 0.803 · 0.607 | 0.523 · 0.473 | 0.617 · 0.279 | 0.669 · 0.372 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.601 · 0.471 | 0.199 · 0.005 | 0.513 · 0.513 | 0.487 · 0.091 |
| **six-head CNN, SGD, MGDA** | 0.453 · 0.511 | 0.454 · 0.005 | 0.522 · 0.490 | 0.532 · 0.122 |
| **six-head CNN, SGD, MGDA-GN** | 0.495 · 0.435 | 0.468 · 0.006 | 0.421 · 0.526 | 0.503 · 0.109 |
| **six-head CNN, SGD, MGDA-LN** | 0.495 · 0.542 | 0.424 · 0.006 | 0.530 · 0.563 | 0.498 · 0.124 |
| **six-head CNN, SGD, MGDA-LGN** | 0.595 · 0.521 | 0.303 · 0.005 | 0.535 · 0.567 | 0.511 · 0.136 |
| **six-head CNN, SGD, SVD-PGA** | 0.499 · 0.442 | 0.454 · 0.004 | 0.527 · 0.506 | 0.473 · 0.093 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.506 · 0.407 | 0.424 · 0.006 | 0.512 · 0.567 | 0.478 · 0.099 |
| **six-head CNN, SGD, UPGrad** | 0.494 · 0.513 | 0.456 · 0.005 | 0.520 · 0.538 | 0.528 · 0.147 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.553 [0.539, 0.567] | 0.728 [0.719, 0.738] | 0.608 [0.595, 0.621] | 0.645 · 0.852 | 0.618 · 0.660 | 0.500 · 0.774 | 0.608 · 0.627 | 0.494 · 0.837 |
| **six-head CNN, SGD, MGDA** | 0.674 [0.657, 0.690] | 0.832 [0.823, 0.841] | 0.733 [0.720, 0.745] | 0.656 · 0.862 | 0.676 · 0.857 | 0.708 · 0.901 | 0.646 · 0.768 | 0.691 · 0.877 |
| **six-head CNN, SGD, MGDA-GN** | 0.679 [0.664, 0.693] | 0.820 [0.808, 0.833] | 0.728 [0.715, 0.741] | 0.659 · 0.796 | 0.666 · 0.823 | 0.776 · 0.911 | 0.665 · 0.780 | 0.647 · 0.840 |
| **six-head CNN, SGD, MGDA-LN** | 0.652 [0.638, 0.665] | 0.814 [0.800, 0.829] | 0.715 [0.703, 0.728] | 0.617 · 0.845 | 0.671 · 0.830 | 0.703 · 0.901 | 0.640 · 0.779 | 0.691 · 0.856 |
| **six-head CNN, SGD, MGDA-LGN** | 0.671 [0.656, 0.685] | 0.818 [0.806, 0.831] | 0.716 [0.701, 0.731] | 0.624 · 0.798 | 0.661 · 0.850 | 0.743 · 0.907 | 0.633 · 0.746 | 0.673 · 0.773 |
| **six-head CNN, SGD, SVD-PGA** | 0.667 [0.650, 0.684] | 0.830 [0.821, 0.839] | 0.727 [0.713, 0.741] | 0.631 · 0.879 | 0.690 · 0.860 | 0.691 · 0.910 | 0.637 · 0.754 | 0.698 · 0.835 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.677 [0.661, 0.693] | 0.841 [0.827, 0.854] | 0.749 [0.736, 0.763] | 0.588 · 0.859 | 0.675 · 0.852 | 0.764 · 0.910 | 0.669 · 0.806 | 0.678 · 0.790 |
| **six-head CNN, SGD, UPGrad** | 0.668 [0.653, 0.683] | 0.833 [0.822, 0.845] | 0.730 [0.715, 0.744] | 0.643 · 0.854 | 0.676 · 0.844 | 0.701 · 0.874 | 0.683 · 0.770 | 0.671 · 0.863 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.452 · 0.535 | 0.622 · 0.985 | 0.442 · 0.331 | 0.487 · 0.674 |
| **six-head CNN, SGD, MGDA** | 0.492 · 0.531 | 0.535 · 0.948 | 0.559 · 0.483 | 0.504 · 0.700 |
| **six-head CNN, SGD, MGDA-GN** | 0.494 · 0.523 | 0.537 · 0.958 | 0.500 · 0.382 | 0.519 · 0.708 |
| **six-head CNN, SGD, MGDA-LN** | 0.478 · 0.497 | 0.545 · 0.957 | 0.511 · 0.392 | 0.482 · 0.666 |
| **six-head CNN, SGD, MGDA-LGN** | 0.513 · 0.527 | 0.535 · 0.968 | 0.517 · 0.395 | 0.520 · 0.705 |
| **six-head CNN, SGD, SVD-PGA** | 0.499 · 0.534 | 0.533 · 0.959 | 0.524 · 0.407 | 0.469 · 0.711 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.479 · 0.519 | 0.590 · 0.984 | 0.561 · 0.501 | 0.514 · 0.725 |
| **six-head CNN, SGD, UPGrad** | 0.479 · 0.540 | 0.547 · 0.979 | 0.499 · 0.392 | 0.493 · 0.669 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.512 [0.497, 0.527] | 0.565 [0.553, 0.581] | 0.559 [0.546, 0.573] | 0.578 · 0.735 | 0.595 · 0.608 | 0.500 · 0.690 | 0.552 · 0.509 | 0.460 · 0.525 |
| **six-head CNN, SGD, MGDA** | 0.580 [0.561, 0.601] | 0.629 [0.609, 0.655] | 0.615 [0.597, 0.633] | 0.595 · 0.703 | 0.584 · 0.668 | 0.576 · 0.745 | 0.502 · 0.550 | 0.659 · 0.641 |
| **six-head CNN, SGD, MGDA-GN** | 0.590 [0.573, 0.606] | 0.637 [0.618, 0.661] | 0.624 [0.608, 0.640] | 0.581 · 0.715 | 0.586 · 0.662 | 0.692 · 0.772 | 0.548 · 0.554 | 0.562 · 0.536 |
| **six-head CNN, SGD, MGDA-LN** | 0.553 [0.539, 0.567] | 0.602 [0.585, 0.626] | 0.614 [0.599, 0.630] | 0.524 · 0.708 | 0.591 · 0.616 | 0.577 · 0.763 | 0.508 · 0.564 | 0.659 · 0.554 |
| **six-head CNN, SGD, MGDA-LGN** | 0.588 [0.570, 0.604] | 0.621 [0.599, 0.645] | 0.610 [0.591, 0.629] | 0.597 · 0.657 | 0.571 · 0.667 | 0.632 · 0.763 | 0.468 · 0.446 | 0.641 · 0.594 |
| **six-head CNN, SGD, SVD-PGA** | 0.561 [0.539, 0.581] | 0.630 [0.610, 0.652] | 0.609 [0.591, 0.628] | 0.537 · 0.735 | 0.618 · 0.678 | 0.553 · 0.763 | 0.481 · 0.482 | 0.641 · 0.607 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.592 [0.574, 0.611] | 0.640 [0.617, 0.669] | 0.650 [0.634, 0.665] | 0.526 · 0.745 | 0.579 · 0.642 | 0.674 · 0.780 | 0.547 · 0.551 | 0.626 · 0.597 |
| **six-head CNN, SGD, UPGrad** | 0.578 [0.560, 0.596] | 0.614 [0.594, 0.640] | 0.618 [0.599, 0.637] | 0.564 · 0.692 | 0.571 · 0.635 | 0.598 · 0.636 | 0.575 · 0.539 | 0.642 · 0.567 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.452 · 0.535 | 0.442 · 0.331 | 0.487 · 0.674 |
| **six-head CNN, SGD, MGDA** | 0.492 · 0.531 | 0.559 · 0.483 | 0.504 · 0.700 |
| **six-head CNN, SGD, MGDA-GN** | 0.494 · 0.523 | 0.500 · 0.382 | 0.519 · 0.708 |
| **six-head CNN, SGD, MGDA-LN** | 0.478 · 0.497 | 0.511 · 0.392 | 0.482 · 0.666 |
| **six-head CNN, SGD, MGDA-LGN** | 0.513 · 0.527 | 0.517 · 0.395 | 0.520 · 0.705 |
| **six-head CNN, SGD, SVD-PGA** | 0.499 · 0.534 | 0.524 · 0.407 | 0.469 · 0.711 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.479 · 0.519 | 0.561 · 0.501 | 0.514 · 0.725 |
| **six-head CNN, SGD, UPGrad** | 0.479 · 0.540 | 0.499 · 0.392 | 0.493 · 0.669 |
