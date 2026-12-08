# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.1`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.721 [0.704, 0.739] | 0.799 [0.784, 0.815] | 0.904 [0.896, 0.912] | 0.765 · 0.849 | 0.620 · 0.930 | 0.765 · 0.833 | 0.795 · 0.891 | 0.660 · 0.759 |
| **six-head CNN, SGD, MGDA** | 0.808 [0.792, 0.823] | 0.786 [0.772, 0.802] | 0.914 [0.906, 0.920] | 0.665 · 0.642 | 0.880 · 0.950 | 0.965 · 0.993 | 0.765 · 0.835 | 0.765 · 0.795 |
| **six-head CNN, SGD, MGDA-GN** | 0.797 [0.782, 0.812] | 0.902 [0.887, 0.920] | 0.959 [0.952, 0.966] | 0.450 · 0.663 | 0.965 · 0.995 | 0.975 · 0.993 | 0.710 · 0.944 | 0.885 · 0.939 |
| **six-head CNN, SGD, MGDA-LN** | 0.836 [0.819, 0.852] | 0.913 [0.903, 0.924] | 0.946 [0.939, 0.952] | 0.540 · 0.667 | 0.890 · 0.990 | 0.975 · 0.998 | 0.865 · 0.968 | 0.910 · 0.979 |
| **six-head CNN, SGD, MGDA-LGN** | 0.833 [0.816, 0.850] | 0.890 [0.874, 0.907] | 0.937 [0.927, 0.946] | 0.560 · 0.623 | 0.945 · 0.992 | 0.985 · 0.994 | 0.920 · 0.954 | 0.755 · 0.795 |
| **six-head CNN, SGD, SVD-PGA** | 0.850 [0.834, 0.866] | 0.899 [0.883, 0.914] | 0.948 [0.939, 0.956] | 0.595 · 0.665 | 0.965 · 0.986 | 0.955 · 0.980 | 0.925 · 0.944 | 0.810 · 0.932 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.764 [0.744, 0.784] | 0.771 [0.753, 0.793] | 0.894 [0.884, 0.904] | 0.495 · 0.584 | 0.885 · 0.931 | 0.915 · 0.973 | 0.775 · 0.922 | 0.750 · 0.781 |
| **six-head CNN, SGD, UPGrad** | 0.861 [0.845, 0.877] | 0.908 [0.895, 0.920] | 0.948 [0.942, 0.954] | 0.660 · 0.683 | 0.885 · 0.960 | 0.990 · 0.995 | 0.870 · 0.959 | 0.900 · 0.974 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.564 [0.547, 0.582] | 0.403 [0.385, 0.429] | 0.569 [0.554, 0.583] | 0.506 · 0.482 | 0.576 · 0.522 | 0.500 · 0.378 | 0.539 · 0.265 | 0.599 · 0.375 |
| **six-head CNN, SGD, MGDA** | 0.655 [0.635, 0.674] | 0.476 [0.448, 0.512] | 0.676 [0.654, 0.697] | 0.642 · 0.551 | 0.695 · 0.634 | 0.608 · 0.550 | 0.537 · 0.300 | 0.644 · 0.399 |
| **six-head CNN, SGD, MGDA-GN** | 0.643 [0.624, 0.660] | 0.533 [0.513, 0.560] | 0.734 [0.719, 0.749] | 0.658 · 0.596 | 0.701 · 0.646 | 0.514 · 0.638 | 0.543 · 0.297 | 0.656 · 0.416 |
| **six-head CNN, SGD, MGDA-LN** | 0.642 [0.628, 0.655] | 0.515 [0.496, 0.536] | 0.696 [0.682, 0.710] | 0.654 · 0.576 | 0.703 · 0.635 | 0.500 · 0.535 | 0.539 · 0.256 | 0.711 · 0.443 |
| **six-head CNN, SGD, MGDA-LGN** | 0.610 [0.590, 0.628] | 0.469 [0.444, 0.502] | 0.662 [0.641, 0.681] | 0.600 · 0.502 | 0.686 · 0.605 | 0.509 · 0.513 | 0.520 · 0.247 | 0.619 · 0.417 |
| **six-head CNN, SGD, SVD-PGA** | 0.677 [0.662, 0.691] | 0.504 [0.484, 0.533] | 0.704 [0.691, 0.717] | 0.696 · 0.574 | 0.688 · 0.607 | 0.699 · 0.581 | 0.515 · 0.242 | 0.680 · 0.386 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.640 [0.624, 0.656] | 0.514 [0.494, 0.538] | 0.671 [0.658, 0.683] | 0.664 · 0.586 | 0.701 · 0.653 | 0.514 · 0.341 | 0.520 · 0.212 | 0.595 · 0.376 |
| **six-head CNN, SGD, UPGrad** | 0.638 [0.623, 0.651] | 0.491 [0.463, 0.526] | 0.680 [0.663, 0.695] | 0.663 · 0.548 | 0.701 · 0.630 | 0.500 · 0.572 | 0.536 · 0.206 | 0.690 · 0.438 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.590 · 0.495 | 0.432 · 0.453 | 0.492 · 0.124 |
| **six-head CNN, SGD, MGDA** | 0.593 · 0.527 | 0.535 · 0.506 | 0.464 · 0.092 |
| **six-head CNN, SGD, MGDA-GN** | 0.615 · 0.568 | 0.477 · 0.553 | 0.493 · 0.224 |
| **six-head CNN, SGD, MGDA-LN** | 0.627 · 0.517 | 0.454 · 0.556 | 0.518 · 0.103 |
| **six-head CNN, SGD, MGDA-LGN** | 0.583 · 0.502 | 0.449 · 0.497 | 0.503 · 0.109 |
| **six-head CNN, SGD, SVD-PGA** | 0.612 · 0.498 | 0.500 · 0.542 | 0.489 · 0.116 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.577 · 0.530 | 0.492 · 0.559 | 0.555 · 0.187 |
| **six-head CNN, SGD, UPGrad** | 0.599 · 0.475 | 0.473 · 0.533 | 0.493 · 0.133 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.602 [0.585, 0.617] | 0.346 [0.328, 0.371] | 0.618 [0.604, 0.631] | 0.504 · 0.415 | 0.648 · 0.489 | 0.500 · 0.288 | 0.580 · 0.235 | 0.691 · 0.374 |
| **six-head CNN, SGD, MGDA** | 0.686 [0.666, 0.704] | 0.453 [0.426, 0.490] | 0.739 [0.721, 0.756] | 0.725 · 0.533 | 0.787 · 0.626 | 0.638 · 0.545 | 0.558 · 0.286 | 0.602 · 0.387 |
| **six-head CNN, SGD, MGDA-GN** | 0.694 [0.676, 0.711] | 0.513 [0.492, 0.541] | 0.786 [0.771, 0.800] | 0.753 · 0.584 | 0.787 · 0.630 | 0.521 · 0.570 | 0.567 · 0.295 | 0.723 · 0.399 |
| **six-head CNN, SGD, MGDA-LN** | 0.659 [0.644, 0.673] | 0.446 [0.425, 0.470] | 0.725 [0.711, 0.739] | 0.741 · 0.554 | 0.729 · 0.470 | 0.500 · 0.529 | 0.580 · 0.248 | 0.659 · 0.294 |
| **six-head CNN, SGD, MGDA-LGN** | 0.617 [0.598, 0.636] | 0.391 [0.366, 0.426] | 0.688 [0.669, 0.706] | 0.700 · 0.473 | 0.775 · 0.602 | 0.509 · 0.509 | 0.468 · 0.134 | 0.559 · 0.312 |
| **six-head CNN, SGD, SVD-PGA** | 0.738 [0.725, 0.751] | 0.494 [0.474, 0.521] | 0.782 [0.772, 0.792] | 0.771 · 0.556 | 0.779 · 0.600 | 0.724 · 0.576 | 0.562 · 0.227 | 0.757 · 0.382 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.676 [0.660, 0.692] | 0.459 [0.437, 0.492] | 0.727 [0.715, 0.738] | 0.684 · 0.410 | 0.780 · 0.650 | 0.562 · 0.338 | 0.540 · 0.210 | 0.633 · 0.332 |
| **six-head CNN, SGD, UPGrad** | 0.683 [0.669, 0.696] | 0.471 [0.443, 0.507] | 0.760 [0.746, 0.772] | 0.748 · 0.530 | 0.780 · 0.613 | 0.500 · 0.567 | 0.538 · 0.160 | 0.772 · 0.438 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.590 · 0.495 | 0.390 · 0.005 | 0.432 · 0.453 | 0.492 · 0.124 |
| **six-head CNN, SGD, MGDA** | 0.593 · 0.527 | 0.412 · 0.004 | 0.535 · 0.506 | 0.464 · 0.092 |
| **six-head CNN, SGD, MGDA-GN** | 0.615 · 0.568 | 0.496 · 0.040 | 0.477 · 0.553 | 0.493 · 0.224 |
| **six-head CNN, SGD, MGDA-LN** | 0.627 · 0.517 | 0.380 · 0.004 | 0.454 · 0.556 | 0.518 · 0.103 |
| **six-head CNN, SGD, MGDA-LGN** | 0.583 · 0.502 | 0.351 · 0.004 | 0.449 · 0.497 | 0.503 · 0.109 |
| **six-head CNN, SGD, SVD-PGA** | 0.612 · 0.498 | 0.496 · 0.007 | 0.500 · 0.542 | 0.489 · 0.116 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.577 · 0.530 | 0.430 · 0.005 | 0.492 · 0.559 | 0.555 · 0.187 |
| **six-head CNN, SGD, UPGrad** | 0.599 · 0.475 | 0.470 · 0.005 | 0.473 · 0.533 | 0.493 · 0.133 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.597 [0.584, 0.609] | 0.802 [0.792, 0.811] | 0.683 [0.671, 0.694] | 0.665 · 0.864 | 0.636 · 0.834 | 0.661 · 0.894 | 0.535 · 0.777 | 0.537 · 0.843 |
| **six-head CNN, SGD, MGDA** | 0.683 [0.669, 0.696] | 0.838 [0.829, 0.846] | 0.743 [0.732, 0.753] | 0.608 · 0.849 | 0.675 · 0.856 | 0.779 · 0.907 | 0.669 · 0.776 | 0.683 · 0.861 |
| **six-head CNN, SGD, MGDA-GN** | 0.655 [0.644, 0.666] | 0.839 [0.832, 0.847] | 0.737 [0.728, 0.745] | 0.500 · 0.847 | 0.684 · 0.868 | 0.677 · 0.879 | 0.625 · 0.757 | 0.702 · 0.879 |
| **six-head CNN, SGD, MGDA-LN** | 0.665 [0.651, 0.680] | 0.830 [0.821, 0.840] | 0.712 [0.700, 0.725] | 0.616 · 0.846 | 0.642 · 0.846 | 0.673 · 0.812 | 0.671 · 0.764 | 0.683 · 0.849 |
| **six-head CNN, SGD, MGDA-LGN** | 0.644 [0.627, 0.661] | 0.814 [0.802, 0.826] | 0.708 [0.694, 0.722] | 0.625 · 0.789 | 0.633 · 0.846 | 0.568 · 0.768 | 0.677 · 0.775 | 0.711 · 0.862 |
| **six-head CNN, SGD, SVD-PGA** | 0.667 [0.652, 0.681] | 0.844 [0.836, 0.853] | 0.752 [0.741, 0.762] | 0.630 · 0.852 | 0.669 · 0.862 | 0.686 · 0.886 | 0.671 · 0.793 | 0.692 · 0.880 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.654 [0.637, 0.670] | 0.821 [0.808, 0.836] | 0.720 [0.705, 0.733] | 0.622 · 0.817 | 0.663 · 0.835 | 0.729 · 0.895 | 0.665 · 0.777 | 0.653 · 0.875 |
| **six-head CNN, SGD, UPGrad** | 0.702 [0.689, 0.714] | 0.842 [0.834, 0.850] | 0.752 [0.742, 0.761] | 0.657 · 0.852 | 0.684 · 0.863 | 0.784 · 0.898 | 0.685 · 0.785 | 0.717 · 0.866 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.474 · 0.516 | 0.437 · 0.970 | 0.469 · 0.362 | 0.522 · 0.697 |
| **six-head CNN, SGD, MGDA** | 0.482 · 0.542 | 0.500 · 0.956 | 0.552 · 0.454 | 0.531 · 0.689 |
| **six-head CNN, SGD, MGDA-GN** | 0.513 · 0.544 | 0.492 · 0.966 | 0.585 · 0.474 | 0.443 · 0.672 |
| **six-head CNN, SGD, MGDA-LN** | 0.525 · 0.581 | 0.488 · 0.959 | 0.513 · 0.376 | 0.467 · 0.673 |
| **six-head CNN, SGD, MGDA-LGN** | 0.470 · 0.520 | 0.465 · 0.957 | 0.552 · 0.411 | 0.470 · 0.672 |
| **six-head CNN, SGD, SVD-PGA** | 0.471 · 0.539 | 0.543 · 0.956 | 0.516 · 0.439 | 0.460 · 0.676 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.497 · 0.529 | 0.561 · 0.947 | 0.489 · 0.332 | 0.475 · 0.704 |
| **six-head CNN, SGD, UPGrad** | 0.485 · 0.555 | 0.494 · 0.945 | 0.517 · 0.382 | 0.533 · 0.685 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.514 [0.502, 0.526] | 0.583 [0.566, 0.603] | 0.582 [0.570, 0.595] | 0.583 · 0.700 | 0.524 · 0.612 | 0.512 · 0.735 | 0.500 · 0.563 | 0.535 · 0.523 |
| **six-head CNN, SGD, MGDA** | 0.600 [0.584, 0.616] | 0.624 [0.603, 0.650] | 0.628 [0.613, 0.643] | 0.546 · 0.697 | 0.575 · 0.604 | 0.699 · 0.753 | 0.532 · 0.566 | 0.654 · 0.600 |
| **six-head CNN, SGD, MGDA-GN** | 0.568 [0.555, 0.581] | 0.623 [0.607, 0.644] | 0.617 [0.605, 0.629] | 0.500 · 0.700 | 0.578 · 0.631 | 0.506 · 0.678 | 0.484 · 0.534 | 0.656 · 0.617 |
| **six-head CNN, SGD, MGDA-LN** | 0.576 [0.559, 0.593] | 0.599 [0.578, 0.624] | 0.575 [0.557, 0.593] | 0.586 · 0.719 | 0.602 · 0.599 | 0.506 · 0.522 | 0.531 · 0.512 | 0.601 · 0.560 |
| **six-head CNN, SGD, MGDA-LGN** | 0.565 [0.545, 0.585] | 0.606 [0.585, 0.631] | 0.594 [0.575, 0.613] | 0.569 · 0.694 | 0.564 · 0.570 | 0.480 · 0.531 | 0.567 · 0.549 | 0.637 · 0.583 |
| **six-head CNN, SGD, SVD-PGA** | 0.558 [0.541, 0.576] | 0.629 [0.606, 0.657] | 0.635 [0.619, 0.651] | 0.552 · 0.692 | 0.550 · 0.651 | 0.529 · 0.700 | 0.546 · 0.546 | 0.643 · 0.664 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.569 [0.551, 0.587] | 0.621 [0.599, 0.652] | 0.609 [0.592, 0.626] | 0.512 · 0.677 | 0.622 · 0.669 | 0.617 · 0.806 | 0.569 · 0.535 | 0.624 · 0.595 |
| **six-head CNN, SGD, UPGrad** | 0.603 [0.588, 0.619] | 0.642 [0.625, 0.665] | 0.642 [0.629, 0.655] | 0.558 · 0.715 | 0.578 · 0.607 | 0.710 · 0.765 | 0.565 · 0.571 | 0.636 · 0.610 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.474 · 0.516 | 0.469 · 0.362 | 0.522 · 0.697 |
| **six-head CNN, SGD, MGDA** | 0.482 · 0.542 | 0.552 · 0.454 | 0.531 · 0.689 |
| **six-head CNN, SGD, MGDA-GN** | 0.513 · 0.544 | 0.585 · 0.474 | 0.443 · 0.672 |
| **six-head CNN, SGD, MGDA-LN** | 0.525 · 0.581 | 0.513 · 0.376 | 0.467 · 0.673 |
| **six-head CNN, SGD, MGDA-LGN** | 0.470 · 0.520 | 0.552 · 0.411 | 0.470 · 0.672 |
| **six-head CNN, SGD, SVD-PGA** | 0.471 · 0.539 | 0.516 · 0.439 | 0.460 · 0.676 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.497 · 0.529 | 0.489 · 0.332 | 0.475 · 0.704 |
| **six-head CNN, SGD, UPGrad** | 0.485 · 0.555 | 0.517 · 0.382 | 0.533 · 0.685 |
