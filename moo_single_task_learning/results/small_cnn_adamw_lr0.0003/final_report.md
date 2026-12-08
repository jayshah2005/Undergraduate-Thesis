# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_lr0.0003`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5
- six-head CNN, AdamW, MGDA: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 2, 5; seeds 0–4 on folds 1, 3, 4
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, UPGrad: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.888 [0.874, 0.901] | 0.926 [0.913, 0.938] | 0.967 [0.961, 0.973] | 0.565 · 0.631 | 0.990 · 1.000 | 0.990 · 0.992 | 0.980 · 0.998 | 0.915 · 0.998 |
| **six-head CNN, AdamW, MGDA** | 0.879 [0.864, 0.893] | 0.956 [0.948, 0.965] | 0.980 [0.975, 0.984] | 0.600 · 0.679 | 0.935 · 0.992 | 0.975 · 0.983 | 0.990 · 1.000 | 0.895 · 0.988 |
| **six-head CNN, AdamW, MGDA-GN** | 0.821 [0.805, 0.836] | 0.896 [0.882, 0.911] | 0.947 [0.940, 0.955] | 0.545 · 0.608 | 0.805 · 0.950 | 0.945 · 0.970 | 0.870 · 0.959 | 0.940 · 0.995 |
| **six-head CNN, AdamW, MGDA-LN** | 0.901 [0.889, 0.913] | 0.947 [0.936, 0.958] | 0.975 [0.969, 0.980] | 0.680 · 0.628 | 0.955 · 0.996 | 0.960 · 0.978 | 0.960 · 0.994 | 0.950 · 1.000 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.874 [0.860, 0.888] | 0.945 [0.936, 0.954] | 0.974 [0.969, 0.979] | 0.605 · 0.651 | 0.905 · 0.988 | 0.990 · 0.999 | 0.975 · 0.994 | 0.895 · 0.987 |
| **six-head CNN, AdamW, SVD-PGA** | 0.894 [0.880, 0.907] | 0.949 [0.941, 0.956] | 0.977 [0.972, 0.980] | 0.595 · 0.607 | 0.985 · 0.999 | 0.985 · 0.998 | 0.980 · 0.998 | 0.925 · 0.976 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.873 [0.862, 0.884] | 0.947 [0.937, 0.956] | 0.974 [0.968, 0.979] | 0.545 · 0.668 | 0.985 · 0.999 | 0.990 · 0.998 | 0.945 · 0.986 | 0.900 · 0.967 |
| **six-head CNN, AdamW, UPGrad** | 0.876 [0.864, 0.889] | 0.952 [0.946, 0.958] | 0.977 [0.974, 0.981] | 0.545 · 0.624 | 0.990 · 1.000 | 0.990 · 0.999 | 0.990 · 0.998 | 0.865 · 0.990 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.626 [0.616, 0.636] | 0.480 [0.461, 0.505] | 0.674 [0.663, 0.685] | 0.701 · 0.569 | 0.709 · 0.606 | 0.484 · 0.461 | 0.558 · 0.335 | 0.718 · 0.450 |
| **six-head CNN, AdamW, MGDA** | 0.576 [0.560, 0.592] | 0.440 [0.423, 0.464] | 0.604 [0.590, 0.616] | 0.500 · 0.495 | 0.722 · 0.608 | 0.527 · 0.421 | 0.529 · 0.227 | 0.600 · 0.380 |
| **six-head CNN, AdamW, MGDA-GN** | 0.606 [0.587, 0.624] | 0.418 [0.394, 0.448] | 0.640 [0.623, 0.656] | 0.685 · 0.594 | 0.604 · 0.588 | 0.613 · 0.570 | 0.536 · 0.177 | 0.682 · 0.479 |
| **six-head CNN, AdamW, MGDA-LN** | 0.647 [0.630, 0.663] | 0.463 [0.438, 0.496] | 0.662 [0.645, 0.679] | 0.707 · 0.531 | 0.705 · 0.574 | 0.611 · 0.571 | 0.533 · 0.271 | 0.699 · 0.490 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.625 [0.606, 0.644] | 0.458 [0.441, 0.481] | 0.658 [0.644, 0.672] | 0.661 · 0.544 | 0.693 · 0.622 | 0.551 · 0.518 | 0.525 · 0.218 | 0.685 · 0.472 |
| **six-head CNN, AdamW, SVD-PGA** | 0.602 [0.581, 0.623] | 0.445 [0.431, 0.469] | 0.649 [0.635, 0.663] | 0.570 · 0.483 | 0.697 · 0.658 | 0.509 · 0.540 | 0.585 · 0.266 | 0.680 · 0.452 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.626 [0.606, 0.646] | 0.489 [0.470, 0.516] | 0.693 [0.680, 0.705] | 0.537 · 0.568 | 0.703 · 0.589 | 0.544 · 0.587 | 0.481 · 0.221 | 0.706 · 0.477 |
| **six-head CNN, AdamW, UPGrad** | 0.604 [0.591, 0.617] | 0.452 [0.428, 0.483] | 0.657 [0.638, 0.675] | 0.498 · 0.460 | 0.701 · 0.603 | 0.568 · 0.549 | 0.537 · 0.270 | 0.699 · 0.448 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.539 · 0.465 | 0.427 · 0.517 | 0.517 · 0.165 |
| **six-head CNN, AdamW, MGDA** | 0.522 · 0.510 | 0.427 · 0.499 | 0.504 · 0.107 |
| **six-head CNN, AdamW, MGDA-GN** | 0.466 · 0.382 | 0.465 · 0.444 | 0.500 · 0.138 |
| **six-head CNN, AdamW, MGDA-LN** | 0.489 · 0.433 | 0.475 · 0.498 | 0.534 · 0.154 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.550 · 0.483 | 0.432 · 0.484 | 0.522 · 0.146 |
| **six-head CNN, AdamW, SVD-PGA** | 0.557 · 0.467 | 0.445 · 0.476 | 0.513 · 0.134 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.599 · 0.551 | 0.476 · 0.500 | 0.574 · 0.178 |
| **six-head CNN, AdamW, UPGrad** | 0.495 · 0.517 | 0.450 · 0.481 | 0.539 · 0.108 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.695 [0.686, 0.703] | 0.467 [0.449, 0.492] | 0.754 [0.745, 0.763] | 0.783 · 0.564 | 0.799 · 0.597 | 0.489 · 0.457 | 0.636 · 0.323 | 0.801 · 0.445 |
| **six-head CNN, AdamW, MGDA** | 0.640 [0.624, 0.653] | 0.419 [0.401, 0.443] | 0.686 [0.674, 0.696] | 0.518 · 0.483 | 0.790 · 0.591 | 0.559 · 0.415 | 0.625 · 0.218 | 0.695 · 0.377 |
| **six-head CNN, AdamW, MGDA-GN** | 0.671 [0.654, 0.690] | 0.404 [0.382, 0.435] | 0.727 [0.715, 0.740] | 0.771 · 0.583 | 0.641 · 0.577 | 0.633 · 0.539 | 0.621 · 0.163 | 0.762 · 0.472 |
| **six-head CNN, AdamW, MGDA-LN** | 0.721 [0.705, 0.736] | 0.451 [0.426, 0.484] | 0.746 [0.732, 0.759] | 0.765 · 0.512 | 0.779 · 0.561 | 0.652 · 0.562 | 0.627 · 0.259 | 0.788 · 0.488 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.690 [0.673, 0.707] | 0.441 [0.424, 0.463] | 0.736 [0.725, 0.748] | 0.758 · 0.537 | 0.737 · 0.605 | 0.563 · 0.506 | 0.606 · 0.204 | 0.775 · 0.470 |
| **six-head CNN, AdamW, SVD-PGA** | 0.640 [0.619, 0.660] | 0.406 [0.392, 0.428] | 0.699 [0.687, 0.711] | 0.661 · 0.477 | 0.767 · 0.641 | 0.509 · 0.530 | 0.643 · 0.249 | 0.657 · 0.443 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.686 [0.668, 0.703] | 0.473 [0.454, 0.499] | 0.760 [0.749, 0.770] | 0.657 · 0.560 | 0.791 · 0.578 | 0.552 · 0.578 | 0.507 · 0.207 | 0.790 · 0.471 |
| **six-head CNN, AdamW, UPGrad** | 0.668 [0.655, 0.681] | 0.424 [0.400, 0.457] | 0.729 [0.715, 0.744] | 0.510 · 0.403 | 0.791 · 0.596 | 0.598 · 0.542 | 0.630 · 0.256 | 0.788 · 0.446 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.539 · 0.465 | 0.492 · 0.004 | 0.427 · 0.517 | 0.517 · 0.165 |
| **six-head CNN, AdamW, MGDA** | 0.522 · 0.510 | 0.388 · 0.005 | 0.427 · 0.499 | 0.504 · 0.107 |
| **six-head CNN, AdamW, MGDA-GN** | 0.466 · 0.382 | 0.498 · 0.006 | 0.465 · 0.444 | 0.500 · 0.138 |
| **six-head CNN, AdamW, MGDA-LN** | 0.489 · 0.433 | 0.480 · 0.004 | 0.475 · 0.498 | 0.534 · 0.154 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.550 · 0.483 | 0.466 · 0.005 | 0.432 · 0.484 | 0.522 · 0.146 |
| **six-head CNN, AdamW, SVD-PGA** | 0.557 · 0.467 | 0.422 · 0.005 | 0.445 · 0.476 | 0.513 · 0.134 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.599 · 0.551 | 0.490 · 0.005 | 0.476 · 0.500 | 0.574 · 0.178 |
| **six-head CNN, AdamW, UPGrad** | 0.495 · 0.517 | 0.408 · 0.005 | 0.450 · 0.481 | 0.539 · 0.108 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.692 [0.677, 0.707] | 0.852 [0.844, 0.860] | 0.765 [0.754, 0.776] | 0.629 · 0.853 | 0.690 · 0.867 | 0.729 · 0.916 | 0.677 · 0.783 | 0.715 · 0.879 |
| **six-head CNN, AdamW, MGDA** | 0.684 [0.669, 0.699] | 0.829 [0.816, 0.840] | 0.735 [0.723, 0.746] | 0.656 · 0.795 | 0.646 · 0.803 | 0.734 · 0.898 | 0.667 · 0.795 | 0.727 · 0.872 |
| **six-head CNN, AdamW, MGDA-GN** | 0.697 [0.683, 0.711] | 0.839 [0.829, 0.849] | 0.748 [0.734, 0.762] | 0.656 · 0.871 | 0.698 · 0.822 | 0.710 · 0.902 | 0.677 · 0.791 | 0.733 · 0.869 |
| **six-head CNN, AdamW, MGDA-LN** | 0.682 [0.665, 0.698] | 0.843 [0.833, 0.853] | 0.743 [0.729, 0.756] | 0.648 · 0.882 | 0.679 · 0.864 | 0.684 · 0.878 | 0.675 · 0.803 | 0.726 · 0.858 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.685 [0.671, 0.699] | 0.841 [0.829, 0.853] | 0.758 [0.747, 0.769] | 0.667 · 0.861 | 0.672 · 0.833 | 0.728 · 0.907 | 0.654 · 0.797 | 0.718 · 0.876 |
| **six-head CNN, AdamW, SVD-PGA** | 0.692 [0.677, 0.707] | 0.842 [0.831, 0.852] | 0.754 [0.742, 0.766] | 0.651 · 0.845 | 0.676 · 0.821 | 0.726 · 0.909 | 0.662 · 0.794 | 0.744 · 0.879 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.683 [0.669, 0.697] | 0.824 [0.815, 0.833] | 0.735 [0.722, 0.747] | 0.636 · 0.820 | 0.669 · 0.833 | 0.779 · 0.915 | 0.660 · 0.793 | 0.662 · 0.847 |
| **six-head CNN, AdamW, UPGrad** | 0.688 [0.674, 0.702] | 0.850 [0.841, 0.859] | 0.755 [0.744, 0.765] | 0.637 · 0.864 | 0.672 · 0.852 | 0.755 · 0.913 | 0.677 · 0.800 | 0.709 · 0.878 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.492 · 0.572 | 0.500 · 0.950 | 0.526 · 0.400 | 0.524 · 0.717 |
| **six-head CNN, AdamW, MGDA** | 0.497 · 0.541 | 0.516 · 0.970 | 0.514 · 0.382 | 0.505 · 0.662 |
| **six-head CNN, AdamW, MGDA-GN** | 0.539 · 0.615 | 0.551 · 0.957 | 0.515 · 0.388 | 0.480 · 0.722 |
| **six-head CNN, AdamW, MGDA-LN** | 0.494 · 0.567 | 0.481 · 0.965 | 0.505 · 0.350 | 0.497 · 0.743 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.488 · 0.541 | 0.545 · 0.958 | 0.513 · 0.444 | 0.480 · 0.693 |
| **six-head CNN, AdamW, SVD-PGA** | 0.513 · 0.591 | 0.547 · 0.961 | 0.525 · 0.443 | 0.475 · 0.714 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.519 · 0.527 | 0.496 · 0.950 | 0.512 · 0.379 | 0.514 · 0.717 |
| **six-head CNN, AdamW, UPGrad** | 0.497 · 0.562 | 0.545 · 0.962 | 0.510 · 0.384 | 0.496 · 0.707 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.585 [0.567, 0.604] | 0.651 [0.631, 0.672] | 0.652 [0.635, 0.668] | 0.562 · 0.707 | 0.579 · 0.636 | 0.598 · 0.805 | 0.530 · 0.568 | 0.637 · 0.602 |
| **six-head CNN, AdamW, MGDA** | 0.598 [0.582, 0.616] | 0.631 [0.612, 0.657] | 0.640 [0.626, 0.654] | 0.592 · 0.710 | 0.615 · 0.678 | 0.614 · 0.752 | 0.555 · 0.525 | 0.627 · 0.591 |
| **six-head CNN, AdamW, MGDA-GN** | 0.593 [0.576, 0.610] | 0.655 [0.636, 0.674] | 0.637 [0.617, 0.658] | 0.590 · 0.724 | 0.597 · 0.691 | 0.567 · 0.753 | 0.560 · 0.543 | 0.633 · 0.612 |
| **six-head CNN, AdamW, MGDA-LN** | 0.578 [0.558, 0.599] | 0.660 [0.639, 0.684] | 0.633 [0.616, 0.653] | 0.549 · 0.740 | 0.593 · 0.681 | 0.600 · 0.719 | 0.537 · 0.577 | 0.617 · 0.662 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.581 [0.564, 0.598] | 0.645 [0.626, 0.667] | 0.652 [0.636, 0.668] | 0.582 · 0.730 | 0.577 · 0.640 | 0.612 · 0.764 | 0.511 · 0.554 | 0.646 · 0.659 |
| **six-head CNN, AdamW, SVD-PGA** | 0.590 [0.572, 0.608] | 0.662 [0.641, 0.685] | 0.655 [0.637, 0.672] | 0.567 · 0.737 | 0.605 · 0.675 | 0.597 · 0.778 | 0.547 · 0.610 | 0.635 · 0.657 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.619 [0.603, 0.636] | 0.642 [0.621, 0.668] | 0.642 [0.626, 0.658] | 0.612 · 0.770 | 0.599 · 0.673 | 0.699 · 0.826 | 0.556 · 0.560 | 0.617 · 0.638 |
| **six-head CNN, AdamW, UPGrad** | 0.597 [0.579, 0.614] | 0.647 [0.626, 0.671] | 0.642 [0.626, 0.657] | 0.562 · 0.726 | 0.571 · 0.661 | 0.656 · 0.790 | 0.568 · 0.545 | 0.643 · 0.613 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.492 · 0.572 | 0.526 · 0.400 | 0.524 · 0.717 |
| **six-head CNN, AdamW, MGDA** | 0.497 · 0.541 | 0.514 · 0.382 | 0.505 · 0.662 |
| **six-head CNN, AdamW, MGDA-GN** | 0.539 · 0.615 | 0.515 · 0.388 | 0.480 · 0.722 |
| **six-head CNN, AdamW, MGDA-LN** | 0.494 · 0.567 | 0.505 · 0.350 | 0.497 · 0.743 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.488 · 0.541 | 0.513 · 0.444 | 0.480 · 0.693 |
| **six-head CNN, AdamW, SVD-PGA** | 0.513 · 0.591 | 0.525 · 0.443 | 0.475 · 0.714 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.519 · 0.527 | 0.512 · 0.379 | 0.514 · 0.717 |
| **six-head CNN, AdamW, UPGrad** | 0.497 · 0.562 | 0.510 · 0.384 | 0.496 · 0.707 |
