# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA: seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, UPGrad: seed 0 on folds 2, 4; seeds 0–4 on folds 1, 3, 5

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.886 [0.873, 0.900] | 0.971 [0.965, 0.977] | 0.988 [0.985, 0.991] | 0.625 · 0.765 | 0.990 · 1.000 | 0.975 · 1.000 | 0.930 · 0.997 | 0.910 · 0.995 |
| **six-head CNN, AdamW, MGDA** | 0.867 [0.849, 0.882] | 0.938 [0.927, 0.948] | 0.973 [0.967, 0.978] | 0.665 · 0.681 | 0.910 · 0.965 | 0.975 · 0.996 | 0.855 · 0.918 | 0.930 · 0.997 |
| **six-head CNN, AdamW, MGDA-GN** | 0.865 [0.853, 0.877] | 0.939 [0.931, 0.946] | 0.972 [0.968, 0.976] | 0.550 · 0.553 | 0.995 · 1.000 | 0.944 · 0.989 | 0.985 · 0.999 | 0.850 · 0.976 |
| **six-head CNN, AdamW, MGDA-LN** | 0.848 [0.832, 0.864] | 0.926 [0.913, 0.939] | 0.964 [0.958, 0.971] | 0.555 · 0.619 | 0.915 · 0.982 | 0.929 · 0.928 | 0.965 · 0.994 | 0.875 · 0.982 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.897 [0.885, 0.909] | 0.949 [0.939, 0.959] | 0.977 [0.973, 0.981] | 0.660 · 0.619 | 0.980 · 0.998 | 0.945 · 0.978 | 0.925 · 0.980 | 0.975 · 0.998 |
| **six-head CNN, AdamW, SVD-PGA** | 0.797 [0.781, 0.812] | 0.825 [0.810, 0.840] | 0.905 [0.896, 0.913] | 0.655 · 0.577 | 0.860 · 0.927 | 0.975 · 0.981 | 0.595 · 0.743 | 0.900 · 0.994 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.787 [0.773, 0.801] | 0.875 [0.859, 0.891] | 0.933 [0.924, 0.941] | 0.510 · 0.613 | 0.985 · 0.993 | 0.904 · 0.975 | 0.705 · 0.888 | 0.830 · 0.901 |
| **six-head CNN, AdamW, UPGrad** | 0.889 [0.877, 0.901] | 0.971 [0.966, 0.975] | 0.988 [0.986, 0.990] | 0.580 · 0.673 | 0.950 · 0.988 | 0.995 · 1.000 | 0.970 · 0.999 | 0.950 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.628 [0.608, 0.649] | 0.509 [0.489, 0.532] | 0.675 [0.660, 0.689] | 0.635 · 0.577 | 0.709 · 0.650 | 0.531 · 0.490 | 0.519 · 0.188 | 0.690 · 0.461 |
| **six-head CNN, AdamW, MGDA** | 0.620 [0.605, 0.636] | 0.470 [0.444, 0.500] | 0.659 [0.644, 0.672] | 0.663 · 0.567 | 0.695 · 0.614 | 0.545 · 0.541 | 0.533 · 0.292 | 0.684 · 0.437 |
| **six-head CNN, AdamW, MGDA-GN** | 0.632 [0.618, 0.646] | 0.503 [0.479, 0.530] | 0.671 [0.656, 0.684] | 0.687 · 0.582 | 0.699 · 0.631 | 0.500 · 0.597 | 0.564 · 0.264 | 0.704 · 0.436 |
| **six-head CNN, AdamW, MGDA-LN** | 0.664 [0.643, 0.685] | 0.494 [0.473, 0.519] | 0.694 [0.678, 0.710] | 0.622 · 0.573 | 0.697 · 0.658 | 0.661 · 0.566 | 0.547 · 0.238 | 0.665 · 0.441 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.633 [0.612, 0.656] | 0.466 [0.445, 0.493] | 0.661 [0.643, 0.678] | 0.589 · 0.570 | 0.658 · 0.623 | 0.635 · 0.603 | 0.569 · 0.210 | 0.672 · 0.481 |
| **six-head CNN, AdamW, SVD-PGA** | 0.666 [0.649, 0.684] | 0.478 [0.459, 0.504] | 0.691 [0.677, 0.705] | 0.659 · 0.564 | 0.695 · 0.496 | 0.642 · 0.574 | 0.550 · 0.211 | 0.686 · 0.436 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.611 [0.595, 0.627] | 0.496 [0.472, 0.520] | 0.647 [0.632, 0.662] | 0.664 · 0.588 | 0.701 · 0.608 | 0.456 · 0.334 | 0.493 · 0.205 | 0.641 · 0.451 |
| **six-head CNN, AdamW, UPGrad** | 0.620 [0.604, 0.635] | 0.492 [0.470, 0.517] | 0.673 [0.660, 0.686] | 0.657 · 0.578 | 0.682 · 0.634 | 0.539 · 0.514 | 0.554 · 0.239 | 0.679 · 0.453 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.516 · 0.530 | 0.474 · 0.557 | 0.518 · 0.123 |
| **six-head CNN, AdamW, MGDA** | 0.510 · 0.442 | 0.429 · 0.523 | 0.501 · 0.111 |
| **six-head CNN, AdamW, MGDA-GN** | 0.524 · 0.458 | 0.496 · 0.567 | 0.513 · 0.175 |
| **six-head CNN, AdamW, MGDA-LN** | 0.567 · 0.503 | 0.519 · 0.531 | 0.550 · 0.171 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.498 · 0.389 | 0.524 · 0.545 | 0.486 · 0.123 |
| **six-head CNN, AdamW, SVD-PGA** | 0.576 · 0.482 | 0.506 · 0.507 | 0.501 · 0.138 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.500 · 0.472 | 0.522 · 0.570 | 0.471 · 0.114 |
| **six-head CNN, AdamW, UPGrad** | 0.502 · 0.510 | 0.456 · 0.535 | 0.512 · 0.129 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.699 [0.681, 0.718] | 0.492 [0.473, 0.514] | 0.743 [0.730, 0.755] | 0.715 · 0.572 | 0.791 · 0.639 | 0.588 · 0.477 | 0.581 · 0.173 | 0.772 · 0.457 |
| **six-head CNN, AdamW, MGDA** | 0.700 [0.685, 0.715] | 0.462 [0.438, 0.491] | 0.753 [0.742, 0.762] | 0.762 · 0.562 | 0.787 · 0.614 | 0.568 · 0.506 | 0.627 · 0.287 | 0.767 · 0.434 |
| **six-head CNN, AdamW, MGDA-GN** | 0.687 [0.672, 0.699] | 0.470 [0.444, 0.500] | 0.713 [0.699, 0.727] | 0.772 · 0.574 | 0.757 · 0.600 | 0.500 · 0.555 | 0.611 · 0.238 | 0.791 · 0.431 |
| **six-head CNN, AdamW, MGDA-LN** | 0.721 [0.701, 0.740] | 0.470 [0.450, 0.495] | 0.742 [0.726, 0.757] | 0.724 · 0.567 | 0.772 · 0.644 | 0.699 · 0.543 | 0.574 · 0.195 | 0.726 · 0.425 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.700 [0.680, 0.720] | 0.443 [0.421, 0.469] | 0.727 [0.711, 0.743] | 0.695 · 0.555 | 0.739 · 0.608 | 0.680 · 0.585 | 0.647 · 0.200 | 0.704 · 0.446 |
| **six-head CNN, AdamW, SVD-PGA** | 0.729 [0.713, 0.745] | 0.455 [0.435, 0.481] | 0.746 [0.735, 0.757] | 0.759 · 0.549 | 0.769 · 0.481 | 0.666 · 0.540 | 0.595 · 0.195 | 0.772 · 0.430 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.656 [0.640, 0.671] | 0.463 [0.441, 0.487] | 0.685 [0.672, 0.698] | 0.761 · 0.580 | 0.773 · 0.590 | 0.480 · 0.303 | 0.542 · 0.181 | 0.640 · 0.414 |
| **six-head CNN, AdamW, UPGrad** | 0.686 [0.671, 0.701] | 0.470 [0.450, 0.495] | 0.732 [0.720, 0.744] | 0.751 · 0.566 | 0.744 · 0.625 | 0.549 · 0.510 | 0.642 · 0.236 | 0.754 · 0.445 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.516 · 0.530 | 0.492 · 0.004 | 0.474 · 0.557 | 0.518 · 0.123 |
| **six-head CNN, AdamW, MGDA** | 0.510 · 0.442 | 0.498 · 0.004 | 0.429 · 0.523 | 0.501 · 0.111 |
| **six-head CNN, AdamW, MGDA-GN** | 0.524 · 0.458 | 0.470 · 0.004 | 0.496 · 0.567 | 0.513 · 0.175 |
| **six-head CNN, AdamW, MGDA-LN** | 0.567 · 0.503 | 0.476 · 0.004 | 0.519 · 0.531 | 0.550 · 0.171 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.498 · 0.389 | 0.438 · 0.006 | 0.524 · 0.545 | 0.486 · 0.123 |
| **six-head CNN, AdamW, SVD-PGA** | 0.576 · 0.482 | 0.484 · 0.006 | 0.506 · 0.507 | 0.501 · 0.138 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.500 · 0.472 | 0.440 · 0.004 | 0.522 · 0.570 | 0.471 · 0.114 |
| **six-head CNN, AdamW, UPGrad** | 0.502 · 0.510 | 0.466 · 0.004 | 0.456 · 0.535 | 0.512 · 0.129 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.712 [0.696, 0.726] | 0.859 [0.850, 0.868] | 0.766 [0.756, 0.777] | 0.672 · 0.811 | 0.690 · 0.874 | 0.758 · 0.910 | 0.669 · 0.789 | 0.760 · 0.880 |
| **six-head CNN, AdamW, MGDA** | 0.687 [0.672, 0.702] | 0.840 [0.832, 0.849] | 0.754 [0.743, 0.765] | 0.661 · 0.868 | 0.687 · 0.858 | 0.710 · 0.885 | 0.681 · 0.781 | 0.697 · 0.879 |
| **six-head CNN, AdamW, MGDA-GN** | 0.693 [0.681, 0.706] | 0.836 [0.827, 0.846] | 0.745 [0.734, 0.755] | 0.649 · 0.880 | 0.680 · 0.862 | 0.772 · 0.879 | 0.656 · 0.787 | 0.711 · 0.878 |
| **six-head CNN, AdamW, MGDA-LN** | 0.670 [0.655, 0.684] | 0.822 [0.811, 0.834] | 0.722 [0.709, 0.736] | 0.597 · 0.794 | 0.688 · 0.837 | 0.681 · 0.880 | 0.673 · 0.812 | 0.677 · 0.809 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.668 [0.651, 0.683] | 0.815 [0.796, 0.835] | 0.735 [0.717, 0.752] | 0.622 · 0.809 | 0.627 · 0.838 | 0.682 · 0.898 | 0.671 · 0.749 | 0.727 · 0.887 |
| **six-head CNN, AdamW, SVD-PGA** | 0.680 [0.667, 0.693] | 0.834 [0.825, 0.842] | 0.731 [0.720, 0.741] | 0.692 · 0.889 | 0.696 · 0.779 | 0.669 · 0.849 | 0.658 · 0.808 | 0.725 · 0.878 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.654 [0.637, 0.670] | 0.833 [0.823, 0.842] | 0.732 [0.719, 0.745] | 0.649 · 0.863 | 0.632 · 0.868 | 0.699 · 0.893 | 0.690 · 0.822 | 0.632 · 0.739 |
| **six-head CNN, AdamW, UPGrad** | 0.689 [0.674, 0.703] | 0.838 [0.831, 0.846] | 0.750 [0.739, 0.761] | 0.656 · 0.828 | 0.666 · 0.845 | 0.726 · 0.911 | 0.692 · 0.789 | 0.718 · 0.872 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.517 · 0.564 | 0.549 · 0.968 | 0.510 · 0.366 | 0.558 · 0.721 |
| **six-head CNN, AdamW, MGDA** | 0.469 · 0.517 | 0.500 · 0.944 | 0.519 · 0.432 | 0.514 · 0.690 |
| **six-head CNN, AdamW, MGDA-GN** | 0.511 · 0.548 | 0.498 · 0.943 | 0.526 · 0.388 | 0.498 · 0.681 |
| **six-head CNN, AdamW, MGDA-LN** | 0.502 · 0.540 | 0.494 · 0.969 | 0.512 · 0.356 | 0.461 · 0.679 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.496 · 0.564 | 0.545 · 0.957 | 0.531 · 0.397 | 0.452 · 0.674 |
| **six-head CNN, AdamW, SVD-PGA** | 0.504 · 0.523 | 0.543 · 0.962 | 0.508 · 0.337 | 0.457 · 0.669 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.468 · 0.556 | 0.561 · 0.964 | 0.503 · 0.363 | 0.488 · 0.705 |
| **six-head CNN, AdamW, UPGrad** | 0.484 · 0.544 | 0.498 · 0.947 | 0.505 · 0.354 | 0.504 · 0.657 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.606 [0.587, 0.624] | 0.661 [0.640, 0.686] | 0.655 [0.639, 0.670] | 0.588 · 0.717 | 0.591 · 0.667 | 0.652 · 0.788 | 0.539 · 0.560 | 0.643 · 0.602 |
| **six-head CNN, AdamW, MGDA** | 0.580 [0.562, 0.599] | 0.639 [0.618, 0.663] | 0.642 [0.627, 0.659] | 0.580 · 0.733 | 0.579 · 0.645 | 0.596 · 0.699 | 0.530 · 0.561 | 0.619 · 0.612 |
| **six-head CNN, AdamW, MGDA-GN** | 0.610 [0.595, 0.626] | 0.630 [0.610, 0.655] | 0.628 [0.611, 0.644] | 0.592 · 0.745 | 0.571 · 0.628 | 0.691 · 0.739 | 0.549 · 0.540 | 0.652 · 0.644 |
| **six-head CNN, AdamW, MGDA-LN** | 0.581 [0.562, 0.599] | 0.616 [0.594, 0.642] | 0.614 [0.595, 0.631] | 0.564 · 0.702 | 0.584 · 0.617 | 0.543 · 0.677 | 0.576 · 0.573 | 0.592 · 0.605 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.567 [0.547, 0.585] | 0.613 [0.589, 0.646] | 0.627 [0.604, 0.650] | 0.543 · 0.685 | 0.573 · 0.683 | 0.523 · 0.741 | 0.561 · 0.534 | 0.627 · 0.661 |
| **six-head CNN, AdamW, SVD-PGA** | 0.558 [0.542, 0.574] | 0.616 [0.596, 0.640] | 0.612 [0.597, 0.628] | 0.575 · 0.779 | 0.602 · 0.584 | 0.512 · 0.617 | 0.526 · 0.556 | 0.629 · 0.620 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.574 [0.554, 0.593] | 0.640 [0.618, 0.665] | 0.631 [0.615, 0.646] | 0.546 · 0.731 | 0.579 · 0.689 | 0.578 · 0.713 | 0.581 · 0.598 | 0.655 · 0.588 |
| **six-head CNN, AdamW, UPGrad** | 0.585 [0.567, 0.602] | 0.625 [0.607, 0.648] | 0.635 [0.616, 0.651] | 0.573 · 0.710 | 0.557 · 0.630 | 0.597 · 0.771 | 0.573 · 0.567 | 0.646 · 0.574 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.517 · 0.564 | 0.510 · 0.366 | 0.558 · 0.721 |
| **six-head CNN, AdamW, MGDA** | 0.469 · 0.517 | 0.519 · 0.432 | 0.514 · 0.690 |
| **six-head CNN, AdamW, MGDA-GN** | 0.511 · 0.548 | 0.526 · 0.388 | 0.498 · 0.681 |
| **six-head CNN, AdamW, MGDA-LN** | 0.502 · 0.540 | 0.512 · 0.356 | 0.461 · 0.679 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.496 · 0.564 | 0.531 · 0.397 | 0.452 · 0.674 |
| **six-head CNN, AdamW, SVD-PGA** | 0.504 · 0.523 | 0.508 · 0.337 | 0.457 · 0.669 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.468 · 0.556 | 0.503 · 0.363 | 0.488 · 0.705 |
| **six-head CNN, AdamW, UPGrad** | 0.484 · 0.544 | 0.505 · 0.354 | 0.504 · 0.657 |
