# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.03_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.858 [0.841, 0.875] | 0.913 [0.896, 0.931] | 0.967 [0.960, 0.973] | 0.605 · 0.751 | 0.910 · 0.893 | 0.990 · 0.999 | 0.890 · 0.952 | 0.895 · 0.975 |
| **six-head small ResNet, SGD, MGDA** | 0.834 [0.817, 0.852] | 0.869 [0.851, 0.887] | 0.942 [0.935, 0.950] | 0.555 · 0.656 | 0.875 · 0.905 | 0.960 · 0.992 | 0.910 · 0.959 | 0.870 · 0.947 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.855 [0.836, 0.872] | 0.861 [0.844, 0.878] | 0.946 [0.937, 0.953] | 0.615 · 0.671 | 0.935 · 0.968 | 0.940 · 1.000 | 0.895 · 0.944 | 0.890 · 0.948 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.852 [0.836, 0.867] | 0.904 [0.891, 0.916] | 0.928 [0.920, 0.935] | 0.580 · 0.676 | 0.940 · 0.983 | 0.980 · 0.999 | 0.885 · 0.965 | 0.875 · 0.990 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.871 [0.855, 0.886] | 0.909 [0.894, 0.924] | 0.951 [0.943, 0.959] | 0.585 · 0.616 | 0.955 · 0.994 | 0.975 · 0.999 | 0.910 · 0.953 | 0.930 · 0.995 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.878 [0.863, 0.893] | 0.947 [0.936, 0.957] | 0.976 [0.970, 0.981] | 0.605 · 0.686 | 0.950 · 0.979 | 0.970 · 0.983 | 0.910 · 0.972 | 0.955 · 0.994 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.814 [0.800, 0.829] | 0.899 [0.887, 0.910] | 0.949 [0.942, 0.955] | 0.580 · 0.735 | 0.915 · 0.970 | 0.985 · 0.994 | 0.815 · 0.960 | 0.775 · 0.958 |
| **six-head small ResNet, SGD, UPGrad** | 0.849 [0.833, 0.865] | 0.933 [0.922, 0.944] | 0.967 [0.962, 0.972] | 0.565 · 0.669 | 0.970 · 0.983 | 1.000 · 1.000 | 0.920 · 0.945 | 0.790 · 0.967 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.613 [0.597, 0.628] | 0.452 [0.427, 0.488] | 0.635 [0.619, 0.651] | 0.585 · 0.517 | 0.670 · 0.639 | 0.500 · 0.416 | 0.561 · 0.257 | 0.688 · 0.395 |
| **six-head small ResNet, SGD, MGDA** | 0.597 [0.578, 0.615] | 0.471 [0.447, 0.504] | 0.637 [0.622, 0.653] | 0.511 · 0.531 | 0.701 · 0.636 | 0.555 · 0.551 | 0.537 · 0.290 | 0.661 · 0.432 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.603 [0.585, 0.621] | 0.501 [0.480, 0.525] | 0.667 [0.652, 0.680] | 0.596 · 0.567 | 0.680 · 0.624 | 0.521 · 0.534 | 0.558 · 0.279 | 0.643 · 0.415 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.666 [0.648, 0.684] | 0.504 [0.484, 0.530] | 0.701 [0.685, 0.717] | 0.583 · 0.531 | 0.701 · 0.624 | 0.608 · 0.572 | 0.552 · 0.280 | 0.695 · 0.447 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.651 [0.637, 0.665] | 0.504 [0.478, 0.530] | 0.666 [0.650, 0.682] | 0.542 · 0.517 | 0.693 · 0.648 | 0.690 · 0.520 | 0.552 · 0.236 | 0.708 · 0.448 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.637 [0.623, 0.651] | 0.495 [0.475, 0.521] | 0.671 [0.657, 0.686] | 0.678 · 0.531 | 0.701 · 0.673 | 0.510 · 0.482 | 0.515 · 0.203 | 0.692 · 0.429 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.599 [0.585, 0.613] | 0.459 [0.441, 0.482] | 0.641 [0.624, 0.657] | 0.570 · 0.540 | 0.707 · 0.629 | 0.495 · 0.438 | 0.499 · 0.208 | 0.706 · 0.387 |
| **six-head small ResNet, SGD, UPGrad** | 0.609 [0.598, 0.619] | 0.484 [0.464, 0.512] | 0.665 [0.651, 0.680] | 0.646 · 0.536 | 0.701 · 0.628 | 0.495 · 0.474 | 0.529 · 0.274 | 0.705 · 0.454 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.506 · 0.459 | 0.515 · 0.524 | 0.543 · 0.113 |
| **six-head small ResNet, SGD, MGDA** | 0.507 · 0.502 | 0.456 · 0.524 | 0.511 · 0.119 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.511 · 0.525 | 0.444 · 0.543 | 0.487 · 0.105 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.600 · 0.467 | 0.558 · 0.553 | 0.526 · 0.115 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.509 · 0.505 | 0.557 · 0.577 | 0.542 · 0.109 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.528 · 0.528 | 0.538 · 0.531 | 0.496 · 0.100 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.513 · 0.449 | 0.446 · 0.548 | 0.485 · 0.105 |
| **six-head small ResNet, SGD, UPGrad** | 0.523 · 0.460 | 0.423 · 0.539 | 0.482 · 0.104 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.653 [0.638, 0.667] | 0.368 [0.350, 0.394] | 0.685 [0.671, 0.699] | 0.710 · 0.503 | 0.756 · 0.629 | 0.500 · 0.410 | 0.616 · 0.257 | 0.648 · 0.252 |
| **six-head small ResNet, SGD, MGDA** | 0.681 [0.664, 0.698] | 0.455 [0.429, 0.486] | 0.716 [0.704, 0.727] | 0.677 · 0.525 | 0.791 · 0.629 | 0.568 · 0.461 | 0.630 · 0.284 | 0.726 · 0.431 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.679 [0.663, 0.697] | 0.482 [0.461, 0.507] | 0.733 [0.721, 0.746] | 0.715 · 0.557 | 0.780 · 0.615 | 0.540 · 0.520 | 0.645 · 0.275 | 0.706 · 0.394 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.709 [0.693, 0.727] | 0.477 [0.456, 0.505] | 0.764 [0.750, 0.777] | 0.622 · 0.488 | 0.791 · 0.612 | 0.629 · 0.567 | 0.563 · 0.276 | 0.778 · 0.447 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.658 [0.643, 0.671] | 0.338 [0.325, 0.355] | 0.654 [0.637, 0.668] | 0.681 · 0.501 | 0.603 · 0.301 | 0.589 · 0.295 | 0.553 · 0.141 | 0.791 · 0.444 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.657 [0.643, 0.671] | 0.420 [0.399, 0.449] | 0.678 [0.663, 0.693] | 0.758 · 0.512 | 0.780 · 0.659 | 0.516 · 0.476 | 0.519 · 0.151 | 0.649 · 0.264 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.653 [0.639, 0.666] | 0.424 [0.404, 0.446] | 0.694 [0.679, 0.708] | 0.690 · 0.527 | 0.784 · 0.619 | 0.496 · 0.428 | 0.582 · 0.194 | 0.700 · 0.351 |
| **six-head small ResNet, SGD, UPGrad** | 0.613 [0.601, 0.624] | 0.363 [0.345, 0.389] | 0.660 [0.644, 0.676] | 0.616 · 0.466 | 0.629 · 0.519 | 0.417 · 0.285 | 0.625 · 0.263 | 0.775 · 0.447 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.506 · 0.459 | 0.412 · 0.006 | 0.515 · 0.524 | 0.543 · 0.113 |
| **six-head small ResNet, SGD, MGDA** | 0.507 · 0.502 | 0.498 · 0.010 | 0.456 · 0.524 | 0.511 · 0.119 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.511 · 0.525 | 0.494 · 0.005 | 0.444 · 0.543 | 0.487 · 0.105 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.600 · 0.467 | 0.444 · 0.004 | 0.558 · 0.553 | 0.526 · 0.115 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.509 · 0.505 | 0.765 · 0.011 | 0.557 · 0.577 | 0.542 · 0.109 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.528 · 0.528 | 0.386 · 0.005 | 0.538 · 0.531 | 0.496 · 0.100 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.513 · 0.449 | 0.426 · 0.004 | 0.446 · 0.548 | 0.485 · 0.105 |
| **six-head small ResNet, SGD, UPGrad** | 0.523 · 0.460 | 0.783 · 0.010 | 0.423 · 0.539 | 0.482 · 0.104 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.691 [0.674, 0.709] | 0.847 [0.836, 0.858] | 0.753 [0.740, 0.765] | 0.637 · 0.857 | 0.688 · 0.845 | 0.768 · 0.910 | 0.640 · 0.777 | 0.697 · 0.867 |
| **six-head small ResNet, SGD, MGDA** | 0.669 [0.656, 0.682] | 0.830 [0.820, 0.840] | 0.740 [0.729, 0.751] | 0.620 · 0.841 | 0.677 · 0.864 | 0.679 · 0.893 | 0.660 · 0.767 | 0.689 · 0.864 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.677 [0.662, 0.692] | 0.846 [0.838, 0.853] | 0.741 [0.730, 0.751] | 0.660 · 0.815 | 0.667 · 0.854 | 0.673 · 0.865 | 0.667 · 0.799 | 0.711 · 0.880 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.664 [0.649, 0.678] | 0.826 [0.817, 0.835] | 0.727 [0.714, 0.739] | 0.661 · 0.846 | 0.668 · 0.862 | 0.678 · 0.887 | 0.640 · 0.744 | 0.706 · 0.852 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.684 [0.666, 0.701] | 0.842 [0.831, 0.853] | 0.746 [0.731, 0.761] | 0.623 · 0.871 | 0.679 · 0.846 | 0.714 · 0.845 | 0.688 · 0.812 | 0.704 · 0.873 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.666 [0.649, 0.683] | 0.818 [0.805, 0.831] | 0.715 [0.700, 0.729] | 0.666 · 0.855 | 0.679 · 0.754 | 0.694 · 0.826 | 0.644 · 0.796 | 0.669 · 0.861 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.662 [0.645, 0.678] | 0.833 [0.824, 0.843] | 0.719 [0.704, 0.733] | 0.634 · 0.824 | 0.657 · 0.857 | 0.671 · 0.879 | 0.679 · 0.814 | 0.696 · 0.873 |
| **six-head small ResNet, SGD, UPGrad** | 0.666 [0.650, 0.682] | 0.843 [0.835, 0.852] | 0.736 [0.723, 0.750] | 0.539 · 0.857 | 0.671 · 0.852 | 0.695 · 0.882 | 0.656 · 0.774 | 0.708 · 0.872 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.515 · 0.541 | 0.586 · 0.966 | 0.535 · 0.482 | 0.542 · 0.676 |
| **six-head small ResNet, SGD, MGDA** | 0.503 · 0.521 | 0.498 · 0.947 | 0.512 · 0.403 | 0.476 · 0.702 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.529 · 0.563 | 0.537 · 0.973 | 0.527 · 0.408 | 0.459 · 0.697 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.483 · 0.535 | 0.524 · 0.941 | 0.513 · 0.416 | 0.474 · 0.693 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.496 · 0.580 | 0.502 · 0.964 | 0.557 · 0.487 | 0.529 · 0.739 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.494 · 0.542 | 0.531 · 0.957 | 0.499 · 0.334 | 0.501 · 0.665 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.482 · 0.519 | 0.494 · 0.972 | 0.537 · 0.405 | 0.476 · 0.676 |
| **six-head small ResNet, SGD, UPGrad** | 0.509 · 0.579 | 0.533 · 0.967 | 0.561 · 0.444 | 0.463 · 0.674 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.609 [0.589, 0.630] | 0.631 [0.613, 0.654] | 0.645 [0.628, 0.663] | 0.605 · 0.704 | 0.588 · 0.601 | 0.685 · 0.786 | 0.490 · 0.504 | 0.631 · 0.607 |
| **six-head small ResNet, SGD, MGDA** | 0.586 [0.569, 0.602] | 0.630 [0.613, 0.652] | 0.624 [0.608, 0.640] | 0.589 · 0.713 | 0.577 · 0.633 | 0.546 · 0.700 | 0.533 · 0.536 | 0.660 · 0.626 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.585 [0.568, 0.602] | 0.637 [0.621, 0.657] | 0.625 [0.611, 0.641] | 0.622 · 0.723 | 0.566 · 0.630 | 0.506 · 0.634 | 0.568 · 0.544 | 0.652 · 0.620 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.549 [0.532, 0.565] | 0.612 [0.591, 0.638] | 0.604 [0.586, 0.621] | 0.559 · 0.721 | 0.578 · 0.632 | 0.517 · 0.708 | 0.495 · 0.487 | 0.656 · 0.618 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.610 [0.591, 0.630] | 0.672 [0.649, 0.701] | 0.657 [0.639, 0.674] | 0.549 · 0.705 | 0.621 · 0.677 | 0.690 · 0.749 | 0.566 · 0.568 | 0.613 · 0.652 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.571 [0.552, 0.591] | 0.600 [0.583, 0.624] | 0.594 [0.574, 0.614] | 0.589 · 0.707 | 0.584 · 0.641 | 0.566 · 0.621 | 0.523 · 0.574 | 0.633 · 0.560 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.560 [0.540, 0.579] | 0.588 [0.565, 0.617] | 0.587 [0.565, 0.607] | 0.550 · 0.666 | 0.560 · 0.583 | 0.510 · 0.679 | 0.575 · 0.555 | 0.655 · 0.625 |
| **six-head small ResNet, SGD, UPGrad** | 0.585 [0.565, 0.604] | 0.626 [0.608, 0.648] | 0.622 [0.605, 0.639] | 0.513 · 0.709 | 0.560 · 0.582 | 0.596 · 0.753 | 0.548 · 0.551 | 0.621 · 0.601 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.515 · 0.541 | 0.535 · 0.482 | 0.542 · 0.676 |
| **six-head small ResNet, SGD, MGDA** | 0.503 · 0.521 | 0.512 · 0.403 | 0.476 · 0.702 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.529 · 0.563 | 0.527 · 0.408 | 0.459 · 0.697 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.483 · 0.535 | 0.513 · 0.416 | 0.474 · 0.693 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.496 · 0.580 | 0.557 · 0.487 | 0.529 · 0.739 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.494 · 0.542 | 0.499 · 0.334 | 0.501 · 0.665 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.482 · 0.519 | 0.537 · 0.405 | 0.476 · 0.676 |
| **six-head small ResNet, SGD, UPGrad** | 0.509 · 0.579 | 0.561 · 0.444 | 0.463 · 0.674 |
