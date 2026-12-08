# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, MGDA-GN: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 2; seeds 0–4 on folds 3, 4, 5
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on folds 1, 2; seeds 0, 1 on folds 4, 5; seeds 0, 1, 2 on fold 3
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.901 [0.889, 0.913] | 0.958 [0.944, 0.970] | 0.983 [0.979, 0.987] | 0.630 · 0.759 | 0.995 · 0.996 | 0.995 · 1.000 | 0.960 · 0.968 | 0.925 · 0.999 |
| **six-head small ResNet, SGD, MGDA** | 0.869 [0.854, 0.883] | 0.887 [0.872, 0.901] | 0.937 [0.931, 0.943] | 0.690 · 0.643 | 0.815 · 0.856 | 0.995 · 0.999 | 0.915 · 0.950 | 0.930 · 0.991 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.874 [0.859, 0.889] | 0.926 [0.915, 0.936] | 0.965 [0.959, 0.969] | 0.665 · 0.603 | 0.860 · 0.926 | 0.990 · 1.000 | 0.885 · 0.956 | 0.970 · 1.000 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.827 [0.811, 0.842] | 0.877 [0.860, 0.894] | 0.933 [0.924, 0.942] | 0.450 · 0.552 | 0.935 · 0.977 | 0.985 · 0.996 | 0.885 · 0.953 | 0.880 · 0.925 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.895 [0.881, 0.909] | 0.917 [0.904, 0.931] | 0.954 [0.948, 0.961] | 0.695 · 0.672 | 0.940 · 0.984 | 0.990 · 0.999 | 0.970 · 0.983 | 0.880 · 0.998 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.901 [0.888, 0.913] | 0.943 [0.936, 0.950] | 0.974 [0.970, 0.978] | 0.625 · 0.621 | 0.955 · 0.996 | 0.985 · 0.999 | 0.985 · 0.998 | 0.955 · 1.000 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.894 [0.881, 0.907] | 0.950 [0.945, 0.956] | 0.977 [0.974, 0.980] | 0.645 · 0.612 | 0.965 · 0.998 | 0.985 · 1.000 | 0.975 · 0.999 | 0.900 · 0.995 |
| **six-head small ResNet, SGD, UPGrad** | 0.899 [0.886, 0.911] | 0.949 [0.941, 0.956] | 0.964 [0.959, 0.968] | 0.635 · 0.722 | 0.970 · 0.993 | 0.975 · 0.999 | 0.955 · 0.976 | 0.960 · 0.997 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.627 [0.611, 0.642] | 0.466 [0.441, 0.503] | 0.669 [0.651, 0.687] | 0.673 · 0.531 | 0.689 · 0.528 | 0.500 · 0.460 | 0.515 · 0.199 | 0.711 · 0.416 |
| **six-head small ResNet, SGD, MGDA** | 0.607 [0.592, 0.621] | 0.461 [0.435, 0.492] | 0.643 [0.626, 0.658] | 0.524 · 0.546 | 0.693 · 0.658 | 0.500 · 0.445 | 0.547 · 0.266 | 0.639 · 0.368 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.619 [0.606, 0.632] | 0.490 [0.468, 0.518] | 0.690 [0.678, 0.702] | 0.664 · 0.585 | 0.701 · 0.606 | 0.500 · 0.526 | 0.562 · 0.223 | 0.702 · 0.438 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.595 [0.582, 0.608] | 0.503 [0.481, 0.529] | 0.678 [0.664, 0.689] | 0.568 · 0.519 | 0.701 · 0.638 | 0.532 · 0.506 | 0.510 · 0.292 | 0.692 · 0.425 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.617 [0.597, 0.636] | 0.500 [0.472, 0.533] | 0.685 [0.668, 0.701] | 0.657 · 0.548 | 0.709 · 0.635 | 0.477 · 0.424 | 0.480 · 0.226 | 0.705 · 0.426 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.634 [0.619, 0.649] | 0.505 [0.480, 0.535] | 0.686 [0.674, 0.697] | 0.654 · 0.576 | 0.701 · 0.633 | 0.479 · 0.429 | 0.597 · 0.219 | 0.704 · 0.432 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.628 [0.609, 0.647] | 0.520 [0.500, 0.548] | 0.693 [0.679, 0.705] | 0.666 · 0.583 | 0.699 · 0.614 | 0.534 · 0.451 | 0.562 · 0.273 | 0.669 · 0.428 |
| **six-head small ResNet, SGD, UPGrad** | 0.660 [0.643, 0.677] | 0.492 [0.467, 0.524] | 0.691 [0.673, 0.709] | 0.617 · 0.496 | 0.701 · 0.620 | 0.677 · 0.587 | 0.555 · 0.258 | 0.682 · 0.424 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.513 · 0.462 | 0.541 · 0.515 | 0.496 · 0.154 |
| **six-head small ResNet, SGD, MGDA** | 0.591 · 0.482 | 0.458 · 0.510 | 0.528 · 0.152 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.501 · 0.548 | 0.451 · 0.498 | 0.496 · 0.132 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.452 · 0.438 | 0.454 · 0.574 | 0.496 · 0.097 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.498 · 0.523 | 0.462 · 0.539 | 0.520 · 0.149 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.487 · 0.564 | 0.539 · 0.533 | 0.521 · 0.112 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.527 · 0.570 | 0.443 · 0.553 | 0.555 · 0.191 |
| **six-head small ResNet, SGD, UPGrad** | 0.519 · 0.451 | 0.572 · 0.537 | 0.481 · 0.097 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.647 [0.631, 0.663] | 0.387 [0.364, 0.416] | 0.696 [0.678, 0.712] | 0.740 · 0.503 | 0.685 · 0.388 | 0.450 · 0.306 | 0.562 · 0.188 | 0.751 · 0.393 |
| **six-head small ResNet, SGD, MGDA** | 0.662 [0.647, 0.676] | 0.432 [0.408, 0.466] | 0.725 [0.712, 0.737] | 0.681 · 0.540 | 0.783 · 0.656 | 0.500 · 0.441 | 0.586 · 0.255 | 0.663 · 0.310 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.692 [0.681, 0.703] | 0.479 [0.458, 0.506] | 0.767 [0.757, 0.776] | 0.757 · 0.582 | 0.791 · 0.595 | 0.509 · 0.520 | 0.648 · 0.215 | 0.786 · 0.433 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.663 [0.650, 0.674] | 0.493 [0.469, 0.519] | 0.764 [0.753, 0.773] | 0.601 · 0.484 | 0.791 · 0.625 | 0.580 · 0.502 | 0.585 · 0.286 | 0.780 · 0.425 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.652 [0.633, 0.672] | 0.464 [0.435, 0.500] | 0.726 [0.710, 0.742] | 0.722 · 0.535 | 0.670 · 0.613 | 0.544 · 0.419 | 0.558 · 0.211 | 0.705 · 0.384 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.701 [0.687, 0.715] | 0.488 [0.465, 0.518] | 0.751 [0.740, 0.761] | 0.755 · 0.569 | 0.787 · 0.622 | 0.501 · 0.424 | 0.652 · 0.205 | 0.788 · 0.427 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.700 [0.682, 0.717] | 0.504 [0.484, 0.531] | 0.756 [0.745, 0.767] | 0.775 · 0.578 | 0.779 · 0.604 | 0.569 · 0.444 | 0.648 · 0.259 | 0.716 · 0.412 |
| **six-head small ResNet, SGD, UPGrad** | 0.721 [0.705, 0.737] | 0.477 [0.451, 0.509] | 0.768 [0.754, 0.782] | 0.689 · 0.473 | 0.791 · 0.610 | 0.683 · 0.544 | 0.617 · 0.256 | 0.762 · 0.424 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.513 · 0.462 | 0.394 · 0.009 | 0.541 · 0.515 | 0.496 · 0.154 |
| **six-head small ResNet, SGD, MGDA** | 0.591 · 0.482 | 0.462 · 0.009 | 0.458 · 0.510 | 0.528 · 0.152 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.501 · 0.548 | 0.498 · 0.004 | 0.451 · 0.498 | 0.496 · 0.132 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.452 · 0.438 | 0.490 · 0.004 | 0.454 · 0.574 | 0.496 · 0.097 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.498 · 0.523 | 0.357 · 0.005 | 0.462 · 0.539 | 0.520 · 0.149 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.487 · 0.564 | 0.492 · 0.004 | 0.539 · 0.533 | 0.521 · 0.112 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.527 · 0.570 | 0.480 · 0.004 | 0.443 · 0.553 | 0.555 · 0.191 |
| **six-head small ResNet, SGD, UPGrad** | 0.519 · 0.451 | 0.464 · 0.010 | 0.572 · 0.537 | 0.481 · 0.097 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.665 [0.649, 0.680] | 0.848 [0.838, 0.857] | 0.747 [0.735, 0.758] | 0.594 · 0.850 | 0.677 · 0.876 | 0.748 · 0.916 | 0.675 · 0.787 | 0.622 · 0.854 |
| **six-head small ResNet, SGD, MGDA** | 0.680 [0.668, 0.693] | 0.851 [0.843, 0.859] | 0.753 [0.743, 0.763] | 0.658 · 0.859 | 0.676 · 0.868 | 0.714 · 0.911 | 0.671 · 0.803 | 0.705 · 0.882 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.681 [0.667, 0.693] | 0.855 [0.847, 0.863] | 0.756 [0.744, 0.768] | 0.659 · 0.845 | 0.657 · 0.864 | 0.731 · 0.905 | 0.671 · 0.792 | 0.698 · 0.879 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.687 [0.668, 0.704] | 0.821 [0.808, 0.834] | 0.725 [0.711, 0.738] | 0.680 · 0.851 | 0.701 · 0.870 | 0.749 · 0.872 | 0.635 · 0.782 | 0.665 · 0.716 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.674 [0.659, 0.689] | 0.831 [0.821, 0.842] | 0.740 [0.729, 0.751] | 0.655 · 0.817 | 0.637 · 0.857 | 0.701 · 0.882 | 0.683 · 0.798 | 0.706 · 0.881 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.682 [0.669, 0.695] | 0.849 [0.840, 0.858] | 0.750 [0.738, 0.761] | 0.650 · 0.812 | 0.681 · 0.847 | 0.701 · 0.909 | 0.675 · 0.809 | 0.716 · 0.876 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.691 [0.676, 0.705] | 0.848 [0.839, 0.856] | 0.749 [0.739, 0.759] | 0.661 · 0.819 | 0.680 · 0.861 | 0.755 · 0.910 | 0.654 · 0.796 | 0.721 · 0.868 |
| **six-head small ResNet, SGD, UPGrad** | 0.675 [0.660, 0.691] | 0.844 [0.837, 0.852] | 0.747 [0.737, 0.758] | 0.657 · 0.847 | 0.684 · 0.872 | 0.737 · 0.901 | 0.610 · 0.784 | 0.716 · 0.874 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.496 · 0.594 | 0.492 · 0.971 | 0.493 · 0.393 | 0.516 · 0.708 |
| **six-head small ResNet, SGD, MGDA** | 0.473 · 0.504 | 0.496 · 0.963 | 0.528 · 0.404 | 0.456 · 0.692 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.466 · 0.533 | 0.498 · 0.975 | 0.515 · 0.421 | 0.485 · 0.692 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.518 · 0.566 | 0.650 · 0.947 | 0.503 · 0.370 | 0.512 · 0.749 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.472 · 0.529 | 0.545 · 0.951 | 0.519 · 0.415 | 0.491 · 0.674 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.493 · 0.529 | 0.498 · 0.971 | 0.523 · 0.403 | 0.469 · 0.679 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.500 · 0.535 | 0.500 · 0.976 | 0.504 · 0.351 | 0.502 · 0.670 |
| **six-head small ResNet, SGD, UPGrad** | 0.461 · 0.514 | 0.496 · 0.959 | 0.516 · 0.369 | 0.490 · 0.684 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.591 [0.573, 0.608] | 0.632 [0.608, 0.661] | 0.633 [0.616, 0.649] | 0.569 · 0.710 | 0.571 · 0.643 | 0.649 · 0.790 | 0.560 · 0.559 | 0.595 · 0.561 |
| **six-head small ResNet, SGD, MGDA** | 0.576 [0.560, 0.591] | 0.640 [0.621, 0.667] | 0.635 [0.621, 0.650] | 0.578 · 0.742 | 0.565 · 0.616 | 0.578 · 0.779 | 0.569 · 0.567 | 0.624 · 0.629 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.579 [0.562, 0.595] | 0.643 [0.624, 0.664] | 0.638 [0.620, 0.657] | 0.579 · 0.755 | 0.560 · 0.603 | 0.608 · 0.788 | 0.562 · 0.563 | 0.607 · 0.619 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.586 [0.565, 0.606] | 0.645 [0.623, 0.671] | 0.615 [0.598, 0.631] | 0.617 · 0.739 | 0.606 · 0.666 | 0.628 · 0.711 | 0.482 · 0.556 | 0.589 · 0.593 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.572 [0.554, 0.590] | 0.626 [0.609, 0.650] | 0.629 [0.613, 0.645] | 0.575 · 0.716 | 0.583 · 0.645 | 0.549 · 0.766 | 0.559 · 0.547 | 0.612 · 0.655 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.574 [0.558, 0.590] | 0.631 [0.613, 0.653] | 0.628 [0.610, 0.646] | 0.569 · 0.705 | 0.577 · 0.588 | 0.544 · 0.787 | 0.568 · 0.556 | 0.626 · 0.607 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.590 [0.571, 0.609] | 0.629 [0.611, 0.652] | 0.633 [0.618, 0.649] | 0.572 · 0.720 | 0.571 · 0.599 | 0.656 · 0.790 | 0.527 · 0.542 | 0.655 · 0.575 |
| **six-head small ResNet, SGD, UPGrad** | 0.580 [0.562, 0.599] | 0.631 [0.616, 0.651] | 0.627 [0.611, 0.643] | 0.580 · 0.707 | 0.578 · 0.649 | 0.610 · 0.767 | 0.526 · 0.533 | 0.648 · 0.603 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.496 · 0.594 | 0.493 · 0.393 | 0.516 · 0.708 |
| **six-head small ResNet, SGD, MGDA** | 0.473 · 0.504 | 0.528 · 0.404 | 0.456 · 0.692 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.466 · 0.533 | 0.515 · 0.421 | 0.485 · 0.692 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.518 · 0.566 | 0.503 · 0.370 | 0.512 · 0.749 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.472 · 0.529 | 0.519 · 0.415 | 0.491 · 0.674 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.493 · 0.529 | 0.523 · 0.403 | 0.469 · 0.679 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.500 · 0.535 | 0.504 · 0.351 | 0.502 · 0.670 |
| **six-head small ResNet, SGD, UPGrad** | 0.461 · 0.514 | 0.516 · 0.369 | 0.490 · 0.684 |
