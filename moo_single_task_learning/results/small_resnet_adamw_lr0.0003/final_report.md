# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_lr0.0003`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, MGDA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, AdamW, UPGrad: seed 0 on folds 1, 3; seeds 0–4 on folds 2, 4, 5

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.898 [0.887, 0.908] | 0.967 [0.962, 0.972] | 0.986 [0.983, 0.988] | 0.565 · 0.637 | 0.980 · 1.000 | 1.000 · 1.000 | 0.975 · 0.992 | 0.970 · 0.998 |
| **six-head small ResNet, AdamW, MGDA** | 0.866 [0.850, 0.880] | 0.890 [0.880, 0.901] | 0.953 [0.948, 0.958] | 0.635 · 0.618 | 0.950 · 0.986 | 0.985 · 0.999 | 0.890 · 0.951 | 0.870 · 0.998 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.793 [0.778, 0.809] | 0.884 [0.868, 0.901] | 0.946 [0.938, 0.954] | 0.415 · 0.554 | 0.950 · 0.995 | 0.990 · 0.998 | 0.750 · 0.964 | 0.865 · 0.861 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.859 [0.843, 0.874] | 0.904 [0.893, 0.915] | 0.951 [0.945, 0.957] | 0.615 · 0.633 | 0.935 · 0.991 | 0.975 · 0.999 | 0.985 · 0.997 | 0.785 · 0.954 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.862 [0.845, 0.879] | 0.914 [0.902, 0.927] | 0.959 [0.952, 0.965] | 0.630 · 0.698 | 0.950 · 0.986 | 0.955 · 0.994 | 0.880 · 0.977 | 0.895 · 0.996 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.781 [0.765, 0.797] | 0.876 [0.866, 0.886] | 0.938 [0.931, 0.944] | 0.435 · 0.568 | 0.910 · 0.989 | 0.990 · 0.996 | 0.735 · 0.962 | 0.835 · 0.993 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.859 [0.845, 0.873] | 0.886 [0.872, 0.901] | 0.944 [0.936, 0.951] | 0.540 · 0.597 | 0.945 · 0.991 | 0.985 · 0.997 | 0.985 · 0.995 | 0.840 · 0.893 |
| **six-head small ResNet, AdamW, UPGrad** | 0.882 [0.870, 0.894] | 0.953 [0.946, 0.959] | 0.980 [0.977, 0.983] | 0.565 · 0.615 | 0.975 · 0.999 | 0.980 · 1.000 | 0.980 · 0.993 | 0.910 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.618 [0.601, 0.633] | 0.501 [0.486, 0.523] | 0.669 [0.657, 0.680] | 0.624 · 0.553 | 0.711 · 0.626 | 0.503 · 0.510 | 0.559 · 0.248 | 0.718 · 0.458 |
| **six-head small ResNet, AdamW, MGDA** | 0.588 [0.560, 0.613] | 0.443 [0.424, 0.472] | 0.658 [0.637, 0.677] | 0.361 · 0.307 | 0.591 · 0.613 | 0.703 · 0.672 | 0.500 · 0.254 | 0.585 · 0.415 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.588 [0.566, 0.608] | 0.449 [0.421, 0.485] | 0.645 [0.626, 0.662] | 0.478 · 0.467 | 0.701 · 0.621 | 0.495 · 0.484 | 0.557 · 0.237 | 0.639 · 0.461 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.607 [0.589, 0.624] | 0.412 [0.393, 0.440] | 0.629 [0.611, 0.647] | 0.521 · 0.488 | 0.691 · 0.571 | 0.563 · 0.538 | 0.546 · 0.206 | 0.708 · 0.417 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.604 [0.585, 0.623] | 0.476 [0.452, 0.510] | 0.645 [0.625, 0.666] | 0.511 · 0.510 | 0.711 · 0.614 | 0.535 · 0.414 | 0.552 · 0.240 | 0.663 · 0.429 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.571 [0.553, 0.589] | 0.493 [0.469, 0.522] | 0.639 [0.624, 0.653] | 0.493 · 0.509 | 0.699 · 0.630 | 0.480 · 0.427 | 0.528 · 0.204 | 0.704 · 0.471 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.605 [0.592, 0.617] | 0.515 [0.496, 0.538] | 0.684 [0.671, 0.696] | 0.692 · 0.567 | 0.703 · 0.653 | 0.449 · 0.439 | 0.542 · 0.254 | 0.664 · 0.462 |
| **six-head small ResNet, AdamW, UPGrad** | 0.615 [0.601, 0.630] | 0.505 [0.482, 0.533] | 0.680 [0.666, 0.693] | 0.655 · 0.552 | 0.686 · 0.629 | 0.523 · 0.528 | 0.546 · 0.237 | 0.708 · 0.440 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.490 · 0.446 | 0.486 · 0.569 | 0.525 · 0.164 |
| **six-head small ResNet, AdamW, MGDA** | 0.478 · 0.435 | 0.622 · 0.626 | 0.540 · 0.123 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.515 · 0.469 | 0.473 · 0.484 | 0.531 · 0.129 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.490 · 0.475 | 0.462 · 0.426 | 0.548 · 0.125 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.483 · 0.416 | 0.464 · 0.561 | 0.524 · 0.124 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.462 · 0.519 | 0.431 · 0.545 | 0.559 · 0.186 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.485 · 0.521 | 0.427 · 0.563 | 0.496 · 0.135 |
| **six-head small ResNet, AdamW, UPGrad** | 0.475 · 0.504 | 0.443 · 0.556 | 0.498 · 0.129 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.631 [0.614, 0.646] | 0.358 [0.345, 0.378] | 0.675 [0.661, 0.689] | 0.650 · 0.439 | 0.707 · 0.566 | 0.505 · 0.441 | 0.635 · 0.238 | 0.676 · 0.246 |
| **six-head small ResNet, AdamW, MGDA** | 0.599 [0.575, 0.624] | 0.365 [0.346, 0.394] | 0.674 [0.656, 0.691] | 0.374 · 0.223 | 0.583 · 0.552 | 0.745 · 0.662 | 0.500 · 0.244 | 0.619 · 0.363 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.619 [0.599, 0.638] | 0.413 [0.386, 0.448] | 0.705 [0.690, 0.718] | 0.475 · 0.402 | 0.791 · 0.620 | 0.440 · 0.316 | 0.613 · 0.231 | 0.715 · 0.459 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.663 [0.646, 0.680] | 0.378 [0.359, 0.403] | 0.698 [0.684, 0.713] | 0.510 · 0.414 | 0.770 · 0.565 | 0.594 · 0.491 | 0.636 · 0.197 | 0.791 · 0.417 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.666 [0.647, 0.686] | 0.412 [0.388, 0.448] | 0.705 [0.685, 0.724] | 0.611 · 0.400 | 0.707 · 0.525 | 0.594 · 0.410 | 0.636 · 0.228 | 0.736 · 0.419 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.627 [0.609, 0.644] | 0.461 [0.440, 0.491] | 0.682 [0.667, 0.697] | 0.532 · 0.468 | 0.759 · 0.621 | 0.493 · 0.270 | 0.601 · 0.184 | 0.791 · 0.469 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.672 [0.660, 0.682] | 0.488 [0.466, 0.513] | 0.741 [0.730, 0.753] | 0.780 · 0.554 | 0.777 · 0.643 | 0.441 · 0.327 | 0.633 · 0.239 | 0.742 · 0.461 |
| **six-head small ResNet, AdamW, UPGrad** | 0.679 [0.663, 0.693] | 0.468 [0.442, 0.500] | 0.737 [0.726, 0.749] | 0.723 · 0.537 | 0.775 · 0.617 | 0.518 · 0.380 | 0.636 · 0.231 | 0.772 · 0.435 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.490 · 0.446 | 0.335 · 0.006 | 0.486 · 0.569 | 0.525 · 0.164 |
| **six-head small ResNet, AdamW, MGDA** | 0.478 · 0.435 | 0.373 · 0.006 | 0.622 · 0.626 | 0.540 · 0.123 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.515 · 0.469 | 0.378 · 0.014 | 0.473 · 0.484 | 0.531 · 0.129 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.490 · 0.475 | 0.398 · 0.010 | 0.462 · 0.426 | 0.548 · 0.125 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.483 · 0.416 | 0.402 · 0.004 | 0.464 · 0.561 | 0.524 · 0.124 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.462 · 0.519 | 0.426 · 0.010 | 0.431 · 0.545 | 0.559 · 0.186 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.485 · 0.521 | 0.472 · 0.009 | 0.427 · 0.563 | 0.496 · 0.135 |
| **six-head small ResNet, AdamW, UPGrad** | 0.475 · 0.504 | 0.450 · 0.022 | 0.443 · 0.556 | 0.498 · 0.129 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.655 [0.637, 0.671] | 0.831 [0.823, 0.839] | 0.729 [0.716, 0.741] | 0.630 · 0.858 | 0.645 · 0.848 | 0.734 · 0.909 | 0.667 · 0.769 | 0.664 · 0.869 |
| **six-head small ResNet, AdamW, MGDA** | 0.672 [0.656, 0.688] | 0.822 [0.812, 0.835] | 0.737 [0.724, 0.749] | 0.671 · 0.795 | 0.618 · 0.826 | 0.718 · 0.904 | 0.665 · 0.779 | 0.697 · 0.856 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.673 [0.656, 0.690] | 0.826 [0.815, 0.837] | 0.732 [0.719, 0.745] | 0.642 · 0.829 | 0.653 · 0.834 | 0.762 · 0.910 | 0.662 · 0.792 | 0.651 · 0.814 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.690 [0.672, 0.707] | 0.846 [0.834, 0.858] | 0.753 [0.739, 0.767] | 0.634 · 0.853 | 0.697 · 0.865 | 0.728 · 0.888 | 0.673 · 0.809 | 0.714 · 0.858 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.659 [0.643, 0.675] | 0.830 [0.819, 0.841] | 0.740 [0.726, 0.754] | 0.587 · 0.816 | 0.684 · 0.862 | 0.701 · 0.898 | 0.675 · 0.792 | 0.702 · 0.877 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.677 [0.661, 0.692] | 0.833 [0.823, 0.843] | 0.736 [0.722, 0.748] | 0.617 · 0.824 | 0.629 · 0.841 | 0.765 · 0.897 | 0.683 · 0.811 | 0.674 · 0.876 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.662 [0.647, 0.678] | 0.834 [0.825, 0.843] | 0.743 [0.732, 0.754] | 0.664 · 0.867 | 0.681 · 0.830 | 0.623 · 0.865 | 0.675 · 0.805 | 0.721 · 0.867 |
| **six-head small ResNet, AdamW, UPGrad** | 0.687 [0.673, 0.700] | 0.848 [0.840, 0.857] | 0.758 [0.748, 0.768] | 0.623 · 0.877 | 0.688 · 0.866 | 0.747 · 0.886 | 0.669 · 0.791 | 0.709 · 0.875 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.475 · 0.504 | 0.578 · 0.951 | 0.480 · 0.352 | 0.468 · 0.687 |
| **six-head small ResNet, AdamW, MGDA** | 0.506 · 0.530 | 0.522 · 0.942 | 0.505 · 0.353 | 0.503 · 0.729 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.510 · 0.575 | 0.539 · 0.956 | 0.472 · 0.338 | 0.520 · 0.726 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.479 · 0.527 | 0.545 · 0.971 | 0.510 · 0.371 | 0.535 · 0.689 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.487 · 0.548 | 0.518 · 0.950 | 0.516 · 0.403 | 0.433 · 0.687 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.522 · 0.543 | 0.531 · 0.951 | 0.487 · 0.329 | 0.542 · 0.734 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.480 · 0.537 | 0.588 · 0.965 | 0.506 · 0.389 | 0.443 · 0.665 |
| **six-head small ResNet, AdamW, UPGrad** | 0.480 · 0.542 | 0.490 · 0.946 | 0.517 · 0.351 | 0.496 · 0.737 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.560 [0.540, 0.580] | 0.619 [0.598, 0.642] | 0.614 [0.597, 0.631] | 0.554 · 0.727 | 0.556 · 0.650 | 0.609 · 0.773 | 0.562 · 0.548 | 0.604 · 0.590 |
| **six-head small ResNet, AdamW, MGDA** | 0.598 [0.577, 0.618] | 0.648 [0.628, 0.673] | 0.639 [0.623, 0.655] | 0.620 · 0.719 | 0.587 · 0.642 | 0.604 · 0.755 | 0.555 · 0.577 | 0.631 · 0.590 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.587 [0.567, 0.608] | 0.650 [0.629, 0.672] | 0.634 [0.617, 0.651] | 0.587 · 0.754 | 0.572 · 0.644 | 0.663 · 0.798 | 0.517 · 0.549 | 0.603 · 0.563 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.589 [0.568, 0.610] | 0.634 [0.611, 0.664] | 0.644 [0.624, 0.664] | 0.557 · 0.697 | 0.598 · 0.648 | 0.612 · 0.765 | 0.538 · 0.563 | 0.639 · 0.593 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.555 [0.536, 0.572] | 0.632 [0.611, 0.659] | 0.631 [0.612, 0.650] | 0.506 · 0.676 | 0.589 · 0.668 | 0.568 · 0.745 | 0.561 · 0.560 | 0.627 · 0.672 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.607 [0.588, 0.625] | 0.642 [0.618, 0.670] | 0.628 [0.610, 0.646] | 0.607 · 0.758 | 0.562 · 0.628 | 0.684 · 0.831 | 0.537 · 0.579 | 0.617 · 0.612 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.545 [0.527, 0.564] | 0.624 [0.606, 0.648] | 0.639 [0.624, 0.653] | 0.532 · 0.752 | 0.576 · 0.617 | 0.497 · 0.650 | 0.553 · 0.546 | 0.655 · 0.623 |
| **six-head small ResNet, AdamW, UPGrad** | 0.597 [0.579, 0.614] | 0.659 [0.639, 0.682] | 0.647 [0.633, 0.661] | 0.570 · 0.752 | 0.584 · 0.662 | 0.638 · 0.775 | 0.562 · 0.549 | 0.631 · 0.607 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.475 · 0.504 | 0.480 · 0.352 | 0.468 · 0.687 |
| **six-head small ResNet, AdamW, MGDA** | 0.506 · 0.530 | 0.505 · 0.353 | 0.503 · 0.729 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.510 · 0.575 | 0.472 · 0.338 | 0.520 · 0.726 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.479 · 0.527 | 0.510 · 0.371 | 0.535 · 0.689 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.487 · 0.548 | 0.516 · 0.403 | 0.433 · 0.687 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.522 · 0.543 | 0.487 · 0.329 | 0.542 · 0.734 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.480 · 0.537 | 0.506 · 0.389 | 0.443 · 0.665 |
| **six-head small ResNet, AdamW, UPGrad** | 0.480 · 0.542 | 0.517 · 0.351 | 0.496 · 0.737 |
