# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.001`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, MGDA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.891 [0.878, 0.904] | 0.953 [0.943, 0.961] | 0.979 [0.975, 0.982] | 0.555 · 0.628 | 0.960 · 0.986 | 1.000 · 1.000 | 0.945 · 0.973 | 0.995 · 1.000 |
| **six-head CNN, SGD, MGDA** | 0.872 [0.858, 0.885] | 0.932 [0.923, 0.942] | 0.972 [0.967, 0.976] | 0.555 · 0.619 | 0.965 · 0.996 | 0.990 · 0.999 | 0.895 · 0.940 | 0.955 · 0.996 |
| **six-head CNN, SGD, MGDA-GN** | 0.890 [0.874, 0.905] | 0.960 [0.952, 0.966] | 0.983 [0.979, 0.986] | 0.650 · 0.685 | 0.970 · 0.996 | 0.995 · 0.999 | 0.920 · 0.978 | 0.915 · 0.993 |
| **six-head CNN, SGD, MGDA-LN** | 0.877 [0.862, 0.892] | 0.937 [0.927, 0.947] | 0.973 [0.968, 0.978] | 0.585 · 0.623 | 0.955 · 0.997 | 0.995 · 1.000 | 0.935 · 0.970 | 0.915 · 0.994 |
| **six-head CNN, SGD, MGDA-LGN** | 0.893 [0.878, 0.907] | 0.958 [0.951, 0.965] | 0.983 [0.979, 0.986] | 0.625 · 0.659 | 0.950 · 0.997 | 0.995 · 1.000 | 0.935 · 0.975 | 0.960 · 0.981 |
| **six-head CNN, SGD, SVD-PGA** | 0.892 [0.877, 0.906] | 0.933 [0.922, 0.942] | 0.974 [0.969, 0.978] | 0.600 · 0.635 | 0.965 · 0.994 | 0.990 · 0.997 | 0.925 · 0.969 | 0.980 · 0.998 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.882 [0.866, 0.897] | 0.938 [0.927, 0.947] | 0.973 [0.968, 0.978] | 0.635 · 0.675 | 0.970 · 0.999 | 0.995 · 0.999 | 0.925 · 0.971 | 0.885 · 0.986 |
| **six-head CNN, SGD, UPGrad** | 0.877 [0.862, 0.892] | 0.965 [0.959, 0.971] | 0.985 [0.983, 0.988] | 0.540 · 0.640 | 0.965 · 0.998 | 0.995 · 1.000 | 0.960 · 0.986 | 0.925 · 0.998 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.633 [0.616, 0.650] | 0.505 [0.477, 0.540] | 0.693 [0.679, 0.708] | 0.681 · 0.572 | 0.701 · 0.636 | 0.547 · 0.523 | 0.547 · 0.230 | 0.704 · 0.449 |
| **six-head CNN, SGD, MGDA** | 0.605 [0.584, 0.626] | 0.386 [0.372, 0.406] | 0.616 [0.599, 0.632] | 0.472 · 0.347 | 0.686 · 0.548 | 0.638 · 0.548 | 0.523 · 0.290 | 0.631 · 0.445 |
| **six-head CNN, SGD, MGDA-GN** | 0.643 [0.622, 0.662] | 0.430 [0.407, 0.463] | 0.645 [0.626, 0.663] | 0.583 · 0.536 | 0.670 · 0.580 | 0.686 · 0.563 | 0.536 · 0.285 | 0.708 · 0.423 |
| **six-head CNN, SGD, MGDA-LN** | 0.644 [0.626, 0.662] | 0.490 [0.471, 0.512] | 0.671 [0.656, 0.686] | 0.666 · 0.529 | 0.703 · 0.622 | 0.629 · 0.515 | 0.542 · 0.225 | 0.691 · 0.445 |
| **six-head CNN, SGD, MGDA-LGN** | 0.634 [0.614, 0.653] | 0.411 [0.390, 0.440] | 0.629 [0.608, 0.649] | 0.491 · 0.436 | 0.662 · 0.588 | 0.700 · 0.542 | 0.532 · 0.230 | 0.691 · 0.453 |
| **six-head CNN, SGD, SVD-PGA** | 0.605 [0.587, 0.622] | 0.377 [0.362, 0.405] | 0.597 [0.579, 0.615] | 0.505 · 0.356 | 0.581 · 0.551 | 0.704 · 0.545 | 0.517 · 0.296 | 0.718 · 0.396 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.617 [0.600, 0.634] | 0.417 [0.397, 0.447] | 0.638 [0.620, 0.655] | 0.603 · 0.555 | 0.577 · 0.587 | 0.713 · 0.566 | 0.511 · 0.276 | 0.723 · 0.438 |
| **six-head CNN, SGD, UPGrad** | 0.609 [0.594, 0.624] | 0.476 [0.454, 0.505] | 0.669 [0.655, 0.682] | 0.504 · 0.488 | 0.701 · 0.627 | 0.588 · 0.523 | 0.542 · 0.330 | 0.702 · 0.448 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.509 · 0.526 | 0.475 · 0.538 | 0.498 · 0.108 |
| **six-head CNN, SGD, MGDA** | 0.505 · 0.458 | 0.487 · 0.474 | 0.539 · 0.168 |
| **six-head CNN, SGD, MGDA-GN** | 0.504 · 0.387 | 0.510 · 0.481 | 0.524 · 0.152 |
| **six-head CNN, SGD, MGDA-LN** | 0.519 · 0.484 | 0.473 · 0.538 | 0.491 · 0.096 |
| **six-head CNN, SGD, MGDA-LGN** | 0.501 · 0.393 | 0.508 · 0.461 | 0.548 · 0.147 |
| **six-head CNN, SGD, SVD-PGA** | 0.506 · 0.378 | 0.461 · 0.429 | 0.535 · 0.127 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.514 · 0.377 | 0.466 · 0.456 | 0.533 · 0.158 |
| **six-head CNN, SGD, UPGrad** | 0.515 · 0.491 | 0.446 · 0.518 | 0.463 · 0.122 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.674 [0.657, 0.690] | 0.464 [0.437, 0.498] | 0.742 [0.730, 0.754] | 0.759 · 0.563 | 0.787 · 0.627 | 0.566 · 0.515 | 0.627 · 0.213 | 0.647 · 0.389 |
| **six-head CNN, SGD, MGDA** | 0.663 [0.642, 0.683] | 0.350 [0.336, 0.369] | 0.690 [0.676, 0.705] | 0.508 · 0.278 | 0.772 · 0.536 | 0.661 · 0.542 | 0.600 · 0.284 | 0.702 · 0.441 |
| **six-head CNN, SGD, MGDA-GN** | 0.720 [0.701, 0.738] | 0.417 [0.393, 0.449] | 0.733 [0.721, 0.747] | 0.648 · 0.479 | 0.760 · 0.566 | 0.760 · 0.556 | 0.608 · 0.273 | 0.795 · 0.419 |
| **six-head CNN, SGD, MGDA-LN** | 0.712 [0.694, 0.729] | 0.477 [0.458, 0.500] | 0.750 [0.738, 0.763] | 0.712 · 0.483 | 0.784 · 0.610 | 0.661 · 0.509 | 0.633 · 0.222 | 0.768 · 0.438 |
| **six-head CNN, SGD, MGDA-LGN** | 0.712 [0.693, 0.729] | 0.388 [0.367, 0.419] | 0.712 [0.697, 0.729] | 0.596 · 0.384 | 0.737 · 0.565 | 0.772 · 0.533 | 0.605 · 0.215 | 0.768 · 0.449 |
| **six-head CNN, SGD, SVD-PGA** | 0.683 [0.666, 0.699] | 0.358 [0.341, 0.385] | 0.693 [0.679, 0.708] | 0.604 · 0.310 | 0.631 · 0.528 | 0.777 · 0.539 | 0.600 · 0.284 | 0.801 · 0.392 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.687 [0.671, 0.703] | 0.404 [0.383, 0.433] | 0.729 [0.716, 0.743] | 0.658 · 0.495 | 0.626 · 0.571 | 0.786 · 0.560 | 0.591 · 0.265 | 0.804 · 0.435 |
| **six-head CNN, SGD, UPGrad** | 0.663 [0.647, 0.678] | 0.448 [0.425, 0.480] | 0.731 [0.718, 0.743] | 0.569 · 0.443 | 0.784 · 0.613 | 0.613 · 0.515 | 0.633 · 0.318 | 0.709 · 0.436 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.509 · 0.526 | 0.406 · 0.008 | 0.475 · 0.538 | 0.498 · 0.108 |
| **six-head CNN, SGD, MGDA** | 0.505 · 0.458 | 0.420 · 0.005 | 0.487 · 0.474 | 0.539 · 0.168 |
| **six-head CNN, SGD, MGDA-GN** | 0.504 · 0.387 | 0.484 · 0.006 | 0.510 · 0.481 | 0.524 · 0.152 |
| **six-head CNN, SGD, MGDA-LN** | 0.519 · 0.484 | 0.470 · 0.006 | 0.473 · 0.538 | 0.491 · 0.096 |
| **six-head CNN, SGD, MGDA-LGN** | 0.501 · 0.393 | 0.454 · 0.005 | 0.508 · 0.461 | 0.548 · 0.147 |
| **six-head CNN, SGD, SVD-PGA** | 0.506 · 0.378 | 0.466 · 0.005 | 0.461 · 0.429 | 0.535 · 0.127 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.514 · 0.377 | 0.484 · 0.005 | 0.466 · 0.456 | 0.533 · 0.158 |
| **six-head CNN, SGD, UPGrad** | 0.515 · 0.491 | 0.394 · 0.005 | 0.446 · 0.518 | 0.463 · 0.122 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.702 [0.691, 0.712] | 0.844 [0.837, 0.853] | 0.751 [0.740, 0.762] | 0.636 · 0.840 | 0.701 · 0.874 | 0.779 · 0.912 | 0.662 · 0.769 | 0.728 · 0.866 |
| **six-head CNN, SGD, MGDA** | 0.688 [0.675, 0.701] | 0.840 [0.831, 0.849] | 0.749 [0.738, 0.759] | 0.682 · 0.835 | 0.660 · 0.825 | 0.734 · 0.907 | 0.665 · 0.792 | 0.713 · 0.881 |
| **six-head CNN, SGD, MGDA-GN** | 0.689 [0.678, 0.700] | 0.849 [0.843, 0.855] | 0.759 [0.750, 0.768] | 0.615 · 0.862 | 0.683 · 0.862 | 0.772 · 0.904 | 0.677 · 0.798 | 0.735 · 0.886 |
| **six-head CNN, SGD, MGDA-LN** | 0.687 [0.671, 0.701] | 0.838 [0.828, 0.848] | 0.750 [0.735, 0.765] | 0.630 · 0.844 | 0.688 · 0.870 | 0.759 · 0.908 | 0.685 · 0.786 | 0.688 · 0.877 |
| **six-head CNN, SGD, MGDA-LGN** | 0.698 [0.684, 0.711] | 0.846 [0.836, 0.855] | 0.765 [0.753, 0.776] | 0.650 · 0.824 | 0.673 · 0.863 | 0.744 · 0.905 | 0.685 · 0.787 | 0.727 · 0.889 |
| **six-head CNN, SGD, SVD-PGA** | 0.676 [0.665, 0.686] | 0.841 [0.834, 0.848] | 0.751 [0.743, 0.760] | 0.620 · 0.868 | 0.633 · 0.843 | 0.773 · 0.909 | 0.662 · 0.803 | 0.732 · 0.885 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.702 [0.692, 0.712] | 0.845 [0.835, 0.854] | 0.761 [0.751, 0.771] | 0.670 · 0.814 | 0.684 · 0.855 | 0.769 · 0.910 | 0.665 · 0.800 | 0.732 · 0.887 |
| **six-head CNN, SGD, UPGrad** | 0.699 [0.689, 0.709] | 0.849 [0.841, 0.858] | 0.758 [0.747, 0.767] | 0.663 · 0.816 | 0.656 · 0.839 | 0.776 · 0.910 | 0.669 · 0.788 | 0.739 · 0.879 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.499 · 0.578 | 0.494 · 0.948 | 0.507 · 0.350 | 0.524 · 0.665 |
| **six-head CNN, SGD, MGDA** | 0.482 · 0.511 | 0.539 · 0.965 | 0.521 · 0.458 | 0.498 · 0.690 |
| **six-head CNN, SGD, MGDA-GN** | 0.493 · 0.564 | 0.590 · 0.967 | 0.506 · 0.475 | 0.478 · 0.685 |
| **six-head CNN, SGD, MGDA-LN** | 0.480 · 0.573 | 0.492 · 0.952 | 0.509 · 0.409 | 0.524 · 0.693 |
| **six-head CNN, SGD, MGDA-LGN** | 0.490 · 0.558 | 0.494 · 0.950 | 0.527 · 0.464 | 0.537 · 0.711 |
| **six-head CNN, SGD, SVD-PGA** | 0.499 · 0.538 | 0.586 · 0.964 | 0.514 · 0.483 | 0.465 · 0.689 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.500 · 0.558 | 0.551 · 0.962 | 0.522 · 0.471 | 0.501 · 0.700 |
| **six-head CNN, SGD, UPGrad** | 0.495 · 0.565 | 0.527 · 0.965 | 0.514 · 0.444 | 0.521 · 0.672 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.609 [0.597, 0.620] | 0.628 [0.611, 0.649] | 0.631 [0.615, 0.648] | 0.556 · 0.690 | 0.605 · 0.662 | 0.699 · 0.773 | 0.555 · 0.524 | 0.626 · 0.563 |
| **six-head CNN, SGD, MGDA** | 0.596 [0.580, 0.612] | 0.644 [0.625, 0.669] | 0.647 [0.634, 0.660] | 0.609 · 0.726 | 0.571 · 0.625 | 0.634 · 0.785 | 0.555 · 0.597 | 0.628 · 0.648 |
| **six-head CNN, SGD, MGDA-GN** | 0.585 [0.571, 0.598] | 0.650 [0.633, 0.673] | 0.658 [0.646, 0.671] | 0.507 · 0.719 | 0.571 · 0.645 | 0.691 · 0.778 | 0.568 · 0.584 | 0.642 · 0.640 |
| **six-head CNN, SGD, MGDA-LN** | 0.584 [0.566, 0.602] | 0.642 [0.620, 0.667] | 0.642 [0.620, 0.662] | 0.539 · 0.704 | 0.584 · 0.671 | 0.682 · 0.779 | 0.544 · 0.559 | 0.594 · 0.636 |
| **six-head CNN, SGD, MGDA-LGN** | 0.596 [0.579, 0.614] | 0.658 [0.641, 0.681] | 0.660 [0.644, 0.676] | 0.572 · 0.731 | 0.577 · 0.620 | 0.637 · 0.765 | 0.536 · 0.579 | 0.649 · 0.641 |
| **six-head CNN, SGD, SVD-PGA** | 0.588 [0.575, 0.601] | 0.647 [0.631, 0.666] | 0.653 [0.641, 0.665] | 0.516 · 0.723 | 0.589 · 0.637 | 0.696 · 0.787 | 0.555 · 0.579 | 0.645 · 0.653 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.610 [0.599, 0.622] | 0.658 [0.639, 0.681] | 0.662 [0.649, 0.675] | 0.589 · 0.733 | 0.583 · 0.651 | 0.690 · 0.794 | 0.555 · 0.571 | 0.645 · 0.658 |
| **six-head CNN, SGD, UPGrad** | 0.612 [0.602, 0.621] | 0.644 [0.626, 0.667] | 0.657 [0.644, 0.669] | 0.597 · 0.728 | 0.578 · 0.621 | 0.697 · 0.777 | 0.554 · 0.528 | 0.639 · 0.617 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.499 · 0.578 | 0.507 · 0.350 | 0.524 · 0.665 |
| **six-head CNN, SGD, MGDA** | 0.482 · 0.511 | 0.521 · 0.458 | 0.498 · 0.690 |
| **six-head CNN, SGD, MGDA-GN** | 0.493 · 0.564 | 0.506 · 0.475 | 0.478 · 0.685 |
| **six-head CNN, SGD, MGDA-LN** | 0.480 · 0.573 | 0.509 · 0.409 | 0.524 · 0.693 |
| **six-head CNN, SGD, MGDA-LGN** | 0.490 · 0.558 | 0.527 · 0.464 | 0.537 · 0.711 |
| **six-head CNN, SGD, SVD-PGA** | 0.499 · 0.538 | 0.514 · 0.483 | 0.465 · 0.689 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.500 · 0.558 | 0.522 · 0.471 | 0.501 · 0.700 |
| **six-head CNN, SGD, UPGrad** | 0.495 · 0.565 | 0.514 · 0.444 | 0.521 · 0.672 |
