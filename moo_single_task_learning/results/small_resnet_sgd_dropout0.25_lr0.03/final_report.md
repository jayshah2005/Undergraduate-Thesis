# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.897 [0.885, 0.909] | 0.938 [0.927, 0.948] | 0.972 [0.966, 0.977] | 0.635 · 0.714 | 0.990 · 0.999 | 0.975 · 0.985 | 0.960 · 0.974 | 0.925 · 0.999 |
| **six-head small ResNet, SGD, MGDA** | 0.850 [0.832, 0.867] | 0.881 [0.865, 0.897] | 0.937 [0.928, 0.946] | 0.655 · 0.693 | 0.930 · 0.953 | 0.965 · 0.993 | 0.815 · 0.890 | 0.885 · 0.985 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.842 [0.828, 0.856] | 0.899 [0.885, 0.912] | 0.954 [0.948, 0.960] | 0.595 · 0.586 | 0.975 · 1.000 | 0.990 · 1.000 | 0.790 · 0.924 | 0.860 · 0.959 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.839 [0.823, 0.855] | 0.912 [0.901, 0.923] | 0.949 [0.942, 0.955] | 0.605 · 0.735 | 0.915 · 0.992 | 0.980 · 0.999 | 0.885 · 0.940 | 0.810 · 0.917 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.887 [0.872, 0.902] | 0.928 [0.914, 0.942] | 0.956 [0.948, 0.964] | 0.645 · 0.639 | 0.975 · 0.989 | 0.964 · 0.993 | 0.945 · 0.970 | 0.905 · 0.971 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.751 [0.735, 0.766] | 0.853 [0.840, 0.865] | 0.928 [0.921, 0.935] | 0.290 · 0.394 | 0.940 · 0.957 | 0.990 · 0.997 | 0.865 · 0.947 | 0.670 · 0.900 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.817 [0.802, 0.832] | 0.871 [0.858, 0.883] | 0.938 [0.931, 0.944] | 0.545 · 0.605 | 0.990 · 0.993 | 0.990 · 0.997 | 0.785 · 0.941 | 0.775 · 0.897 |
| **six-head small ResNet, SGD, UPGrad** | 0.884 [0.869, 0.899] | 0.959 [0.953, 0.967] | 0.979 [0.975, 0.983] | 0.565 · 0.683 | 0.990 · 0.999 | 1.000 · 1.000 | 0.920 · 0.963 | 0.945 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.607 [0.592, 0.621] | 0.480 [0.462, 0.505] | 0.653 [0.641, 0.665] | 0.677 · 0.569 | 0.678 · 0.618 | 0.500 · 0.525 | 0.500 · 0.201 | 0.708 · 0.377 |
| **six-head small ResNet, SGD, MGDA** | 0.641 [0.628, 0.652] | 0.461 [0.443, 0.486] | 0.652 [0.637, 0.667] | 0.684 · 0.539 | 0.701 · 0.636 | 0.500 · 0.638 | 0.530 · 0.284 | 0.687 · 0.433 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.689 [0.671, 0.706] | 0.506 [0.486, 0.533] | 0.703 [0.687, 0.717] | 0.641 · 0.549 | 0.711 · 0.597 | 0.693 · 0.495 | 0.540 · 0.221 | 0.700 · 0.427 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.612 [0.592, 0.630] | 0.447 [0.428, 0.474] | 0.650 [0.635, 0.666] | 0.540 · 0.513 | 0.689 · 0.638 | 0.529 · 0.504 | 0.544 · 0.288 | 0.680 · 0.402 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.575 [0.553, 0.596] | 0.439 [0.415, 0.472] | 0.636 [0.615, 0.655] | 0.519 · 0.411 | 0.705 · 0.637 | 0.509 · 0.472 | 0.499 · 0.228 | 0.699 · 0.426 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.607 [0.591, 0.623] | 0.470 [0.454, 0.495] | 0.656 [0.641, 0.670] | 0.674 · 0.560 | 0.624 · 0.634 | 0.500 · 0.450 | 0.517 · 0.185 | 0.671 · 0.460 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.643 [0.632, 0.653] | 0.499 [0.477, 0.526] | 0.676 [0.664, 0.686] | 0.654 · 0.570 | 0.695 · 0.656 | 0.537 · 0.584 | 0.523 · 0.240 | 0.708 · 0.427 |
| **six-head small ResNet, SGD, UPGrad** | 0.622 [0.612, 0.632] | 0.483 [0.464, 0.510] | 0.665 [0.656, 0.673] | 0.680 · 0.553 | 0.695 · 0.613 | 0.500 · 0.477 | 0.523 · 0.222 | 0.708 · 0.464 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.496 · 0.459 | 0.431 · 0.538 | 0.530 · 0.131 |
| **six-head small ResNet, SGD, MGDA** | 0.613 · 0.519 | 0.450 · 0.488 | 0.500 · 0.101 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.604 · 0.477 | 0.537 · 0.555 | 0.482 · 0.111 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.562 · 0.475 | 0.469 · 0.546 | 0.509 · 0.122 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.495 · 0.447 | 0.418 · 0.505 | 0.536 · 0.136 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.484 · 0.389 | 0.546 · 0.526 | 0.487 · 0.115 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.600 · 0.489 | 0.434 · 0.545 | 0.489 · 0.108 |
| **six-head small ResNet, SGD, UPGrad** | 0.509 · 0.426 | 0.473 · 0.536 | 0.493 · 0.119 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.655 [0.640, 0.670] | 0.392 [0.374, 0.420] | 0.687 [0.673, 0.701] | 0.748 · 0.497 | 0.707 · 0.437 | 0.500 · 0.487 | 0.586 · 0.188 | 0.750 · 0.312 |
| **six-head small ResNet, SGD, MGDA** | 0.670 [0.656, 0.682] | 0.388 [0.369, 0.414] | 0.691 [0.676, 0.704] | 0.754 · 0.513 | 0.677 · 0.379 | 0.500 · 0.616 | 0.568 · 0.282 | 0.755 · 0.428 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.717 [0.699, 0.732] | 0.413 [0.394, 0.443] | 0.730 [0.717, 0.742] | 0.702 · 0.510 | 0.794 · 0.594 | 0.762 · 0.491 | 0.570 · 0.221 | 0.624 · 0.207 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.690 [0.673, 0.706] | 0.443 [0.424, 0.470] | 0.759 [0.748, 0.770] | 0.681 · 0.508 | 0.780 · 0.636 | 0.557 · 0.501 | 0.598 · 0.287 | 0.775 · 0.402 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.634 [0.614, 0.653] | 0.402 [0.378, 0.436] | 0.710 [0.691, 0.728] | 0.598 · 0.370 | 0.776 · 0.627 | 0.509 · 0.468 | 0.583 · 0.212 | 0.751 · 0.355 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.658 [0.643, 0.672] | 0.463 [0.446, 0.487] | 0.754 [0.741, 0.765] | 0.766 · 0.555 | 0.682 · 0.625 | 0.500 · 0.447 | 0.559 · 0.183 | 0.744 · 0.459 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.711 [0.701, 0.720] | 0.487 [0.466, 0.514] | 0.759 [0.750, 0.766] | 0.741 · 0.558 | 0.787 · 0.648 | 0.583 · 0.579 | 0.568 · 0.237 | 0.795 · 0.427 |
| **six-head small ResNet, SGD, UPGrad** | 0.621 [0.610, 0.632] | 0.334 [0.324, 0.349] | 0.656 [0.646, 0.667] | 0.674 · 0.484 | 0.611 · 0.308 | 0.500 · 0.473 | 0.600 · 0.214 | 0.698 · 0.303 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.496 · 0.459 | 0.426 · 0.008 | 0.431 · 0.538 | 0.530 · 0.131 |
| **six-head small ResNet, SGD, MGDA** | 0.613 · 0.519 | 0.424 · 0.005 | 0.450 · 0.488 | 0.500 · 0.101 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.604 · 0.477 | 0.378 · 0.005 | 0.537 · 0.555 | 0.482 · 0.111 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.562 · 0.475 | 0.496 · 0.005 | 0.469 · 0.546 | 0.509 · 0.122 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.495 · 0.447 | 0.454 · 0.005 | 0.418 · 0.505 | 0.536 · 0.136 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.484 · 0.389 | 0.496 · 0.004 | 0.546 · 0.526 | 0.487 · 0.115 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.600 · 0.489 | 0.496 · 0.006 | 0.434 · 0.545 | 0.489 · 0.108 |
| **six-head small ResNet, SGD, UPGrad** | 0.509 · 0.426 | 0.287 · 0.005 | 0.473 · 0.536 | 0.493 · 0.119 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.654 [0.638, 0.671] | 0.836 [0.824, 0.847] | 0.740 [0.727, 0.752] | 0.616 · 0.834 | 0.616 · 0.871 | 0.716 · 0.922 | 0.669 · 0.774 | 0.695 · 0.880 |
| **six-head small ResNet, SGD, MGDA** | 0.656 [0.643, 0.668] | 0.839 [0.831, 0.846] | 0.736 [0.725, 0.746] | 0.608 · 0.845 | 0.638 · 0.861 | 0.686 · 0.910 | 0.658 · 0.764 | 0.672 · 0.870 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.688 [0.674, 0.702] | 0.849 [0.840, 0.859] | 0.762 [0.751, 0.772] | 0.638 · 0.809 | 0.677 · 0.875 | 0.714 · 0.875 | 0.675 · 0.804 | 0.718 · 0.888 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.663 [0.647, 0.678] | 0.838 [0.828, 0.848] | 0.739 [0.726, 0.752] | 0.633 · 0.849 | 0.628 · 0.866 | 0.773 · 0.909 | 0.615 · 0.764 | 0.704 · 0.879 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.668 [0.650, 0.684] | 0.826 [0.817, 0.837] | 0.722 [0.708, 0.736] | 0.628 · 0.851 | 0.693 · 0.862 | 0.699 · 0.900 | 0.671 · 0.774 | 0.686 · 0.871 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.690 [0.673, 0.707] | 0.846 [0.835, 0.856] | 0.759 [0.746, 0.770] | 0.635 · 0.861 | 0.667 · 0.845 | 0.748 · 0.880 | 0.671 · 0.799 | 0.722 · 0.875 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.687 [0.669, 0.703] | 0.845 [0.836, 0.855] | 0.740 [0.727, 0.753] | 0.668 · 0.886 | 0.642 · 0.857 | 0.773 · 0.916 | 0.665 · 0.808 | 0.700 · 0.823 |
| **six-head small ResNet, SGD, UPGrad** | 0.703 [0.690, 0.717] | 0.856 [0.849, 0.863] | 0.768 [0.758, 0.778] | 0.668 · 0.860 | 0.695 · 0.865 | 0.733 · 0.894 | 0.662 · 0.776 | 0.746 · 0.888 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.462 · 0.525 | 0.473 · 0.952 | 0.525 · 0.444 | 0.446 · 0.710 |
| **six-head small ResNet, SGD, MGDA** | 0.515 · 0.559 | 0.494 · 0.963 | 0.512 · 0.388 | 0.482 · 0.698 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.513 · 0.564 | 0.496 · 0.956 | 0.534 · 0.420 | 0.479 · 0.714 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.490 · 0.504 | 0.463 · 0.962 | 0.515 · 0.416 | 0.518 · 0.683 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.477 · 0.511 | 0.473 · 0.942 | 0.511 · 0.364 | 0.475 · 0.684 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.476 · 0.527 | 0.494 · 0.959 | 0.528 · 0.430 | 0.535 · 0.711 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.535 | 0.549 · 0.972 | 0.522 · 0.399 | 0.532 · 0.724 |
| **six-head small ResNet, SGD, UPGrad** | 0.478 · 0.557 | 0.551 · 0.956 | 0.519 · 0.471 | 0.556 · 0.715 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.562 [0.542, 0.582] | 0.641 [0.619, 0.667] | 0.626 [0.610, 0.641] | 0.541 · 0.700 | 0.548 · 0.692 | 0.606 · 0.812 | 0.547 · 0.549 | 0.632 · 0.653 |
| **six-head small ResNet, SGD, MGDA** | 0.574 [0.560, 0.588] | 0.631 [0.615, 0.651] | 0.616 [0.602, 0.631] | 0.583 · 0.702 | 0.596 · 0.667 | 0.524 · 0.766 | 0.496 · 0.511 | 0.653 · 0.602 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.589 [0.570, 0.607] | 0.647 [0.629, 0.669] | 0.649 [0.634, 0.664] | 0.579 · 0.691 | 0.571 · 0.652 | 0.579 · 0.793 | 0.568 · 0.533 | 0.624 · 0.658 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.591 [0.574, 0.608] | 0.631 [0.609, 0.656] | 0.631 [0.613, 0.648] | 0.561 · 0.698 | 0.593 · 0.625 | 0.696 · 0.745 | 0.497 · 0.549 | 0.669 · 0.670 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.562 [0.541, 0.581] | 0.612 [0.587, 0.641] | 0.599 [0.579, 0.619] | 0.560 · 0.722 | 0.601 · 0.641 | 0.553 · 0.775 | 0.538 · 0.556 | 0.607 · 0.592 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.601 [0.583, 0.620] | 0.643 [0.622, 0.669] | 0.651 [0.634, 0.668] | 0.564 · 0.726 | 0.568 · 0.561 | 0.674 · 0.807 | 0.561 · 0.550 | 0.632 · 0.587 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.592 [0.572, 0.610] | 0.631 [0.606, 0.658] | 0.619 [0.601, 0.637] | 0.583 · 0.767 | 0.552 · 0.608 | 0.696 · 0.785 | 0.510 · 0.570 | 0.640 · 0.585 |
| **six-head small ResNet, SGD, UPGrad** | 0.598 [0.581, 0.615] | 0.662 [0.644, 0.685] | 0.661 [0.646, 0.676] | 0.588 · 0.709 | 0.584 · 0.622 | 0.648 · 0.781 | 0.509 · 0.558 | 0.644 · 0.653 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.462 · 0.525 | 0.525 · 0.444 | 0.446 · 0.710 |
| **six-head small ResNet, SGD, MGDA** | 0.515 · 0.559 | 0.512 · 0.388 | 0.482 · 0.698 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.513 · 0.564 | 0.534 · 0.420 | 0.479 · 0.714 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.490 · 0.504 | 0.515 · 0.416 | 0.518 · 0.683 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.477 · 0.511 | 0.511 · 0.364 | 0.475 · 0.684 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.476 · 0.527 | 0.528 · 0.430 | 0.535 · 0.711 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.535 | 0.522 · 0.399 | 0.532 · 0.724 |
| **six-head small ResNet, SGD, UPGrad** | 0.478 · 0.557 | 0.519 · 0.471 | 0.556 · 0.715 |
