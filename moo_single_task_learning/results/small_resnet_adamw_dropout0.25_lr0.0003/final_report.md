# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 2, 4, 5; seeds 0–4 on folds 1, 3
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.892 [0.879, 0.905] | 0.964 [0.958, 0.969] | 0.984 [0.981, 0.987] | 0.565 · 0.618 | 0.990 · 0.999 | 0.990 · 0.999 | 0.965 · 0.992 | 0.950 · 1.000 |
| **six-head small ResNet, AdamW, MGDA** | 0.904 [0.892, 0.916] | 0.937 [0.927, 0.946] | 0.974 [0.969, 0.978] | 0.690 · 0.656 | 0.950 · 0.975 | 0.995 · 1.000 | 0.925 · 0.950 | 0.960 · 0.997 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.832 [0.817, 0.847] | 0.888 [0.876, 0.898] | 0.942 [0.935, 0.948] | 0.645 · 0.614 | 0.965 · 0.985 | 0.975 · 0.999 | 0.985 · 0.995 | 0.590 · 0.970 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.853 [0.837, 0.868] | 0.919 [0.904, 0.933] | 0.962 [0.955, 0.969] | 0.615 · 0.647 | 0.915 · 0.969 | 0.990 · 0.999 | 0.905 · 0.931 | 0.840 · 0.995 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.870 [0.855, 0.886] | 0.914 [0.899, 0.929] | 0.963 [0.956, 0.970] | 0.535 · 0.672 | 0.940 · 0.995 | 0.995 · 0.997 | 0.960 · 0.975 | 0.920 · 0.975 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.840 [0.823, 0.856] | 0.914 [0.902, 0.926] | 0.955 [0.948, 0.962] | 0.620 · 0.677 | 0.800 · 0.964 | 0.960 · 0.983 | 0.865 · 0.892 | 0.955 · 0.996 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.826 [0.811, 0.840] | 0.876 [0.865, 0.885] | 0.939 [0.933, 0.945] | 0.660 · 0.603 | 0.945 · 0.990 | 0.990 · 0.993 | 0.755 · 0.864 | 0.780 · 0.968 |
| **six-head small ResNet, AdamW, UPGrad** | 0.896 [0.888, 0.904] | 0.966 [0.962, 0.970] | 0.984 [0.982, 0.986] | 0.530 · 0.612 | 0.995 · 1.000 | 0.990 · 0.999 | 0.975 · 0.994 | 0.990 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.575 [0.559, 0.591] | 0.474 [0.449, 0.512] | 0.646 [0.630, 0.663] | 0.545 · 0.613 | 0.693 · 0.617 | 0.389 · 0.322 | 0.533 · 0.214 | 0.713 · 0.460 |
| **six-head small ResNet, AdamW, MGDA** | 0.604 [0.582, 0.624] | 0.459 [0.433, 0.492] | 0.634 [0.616, 0.653] | 0.670 · 0.531 | 0.678 · 0.639 | 0.500 · 0.495 | 0.607 · 0.308 | 0.535 · 0.350 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.584 [0.564, 0.604] | 0.457 [0.436, 0.484] | 0.641 [0.626, 0.656] | 0.498 · 0.449 | 0.670 · 0.601 | 0.548 · 0.562 | 0.548 · 0.206 | 0.627 · 0.464 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.647 [0.630, 0.663] | 0.450 [0.425, 0.483] | 0.653 [0.636, 0.670] | 0.663 · 0.523 | 0.654 · 0.614 | 0.707 · 0.556 | 0.529 · 0.198 | 0.677 · 0.506 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.584 [0.569, 0.599] | 0.475 [0.451, 0.503] | 0.644 [0.629, 0.660] | 0.484 · 0.353 | 0.686 · 0.634 | 0.523 · 0.501 | 0.550 · 0.236 | 0.676 · 0.448 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.651 [0.636, 0.666] | 0.473 [0.454, 0.497] | 0.668 [0.652, 0.683] | 0.669 · 0.604 | 0.701 · 0.677 | 0.546 · 0.360 | 0.519 · 0.213 | 0.677 · 0.479 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.619 [0.601, 0.639] | 0.472 [0.450, 0.497] | 0.658 [0.638, 0.677] | 0.574 · 0.556 | 0.691 · 0.621 | 0.629 · 0.628 | 0.510 · 0.182 | 0.683 · 0.418 |
| **six-head small ResNet, AdamW, UPGrad** | 0.600 [0.583, 0.617] | 0.456 [0.434, 0.492] | 0.651 [0.637, 0.664] | 0.629 · 0.530 | 0.705 · 0.563 | 0.449 · 0.374 | 0.544 · 0.181 | 0.708 · 0.408 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.484 · 0.489 | 0.423 · 0.521 | 0.493 · 0.148 |
| **six-head small ResNet, AdamW, MGDA** | 0.559 · 0.483 | 0.498 · 0.529 | 0.471 · 0.093 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.489 · 0.438 | 0.452 · 0.517 | 0.558 · 0.167 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.472 · 0.438 | 0.487 · 0.449 | 0.487 · 0.121 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.498 · 0.496 | 0.447 · 0.551 | 0.530 · 0.159 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.610 · 0.551 | 0.495 · 0.502 | 0.499 · 0.105 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.491 · 0.470 | 0.474 · 0.552 | 0.551 · 0.148 |
| **six-head small ResNet, AdamW, UPGrad** | 0.454 · 0.432 | 0.451 · 0.518 | 0.506 · 0.136 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.643 [0.629, 0.658] | 0.436 [0.410, 0.474] | 0.709 [0.695, 0.724] | 0.637 · 0.545 | 0.783 · 0.603 | 0.402 · 0.263 | 0.627 · 0.203 | 0.769 · 0.453 |
| **six-head small ResNet, AdamW, MGDA** | 0.627 [0.607, 0.646] | 0.396 [0.372, 0.430] | 0.669 [0.653, 0.684] | 0.757 · 0.514 | 0.704 · 0.591 | 0.500 · 0.487 | 0.648 · 0.300 | 0.503 · 0.244 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.627 [0.609, 0.646] | 0.411 [0.391, 0.442] | 0.692 [0.679, 0.706] | 0.496 · 0.363 | 0.729 · 0.575 | 0.558 · 0.557 | 0.633 · 0.192 | 0.689 · 0.460 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.714 [0.698, 0.729] | 0.435 [0.408, 0.468] | 0.734 [0.721, 0.747] | 0.663 · 0.491 | 0.735 · 0.602 | 0.783 · 0.549 | 0.622 · 0.184 | 0.749 · 0.502 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.642 [0.627, 0.656] | 0.453 [0.429, 0.482] | 0.715 [0.700, 0.728] | 0.506 · 0.336 | 0.775 · 0.619 | 0.530 · 0.484 | 0.639 · 0.222 | 0.756 · 0.440 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.711 [0.695, 0.725] | 0.454 [0.434, 0.480] | 0.737 [0.724, 0.751] | 0.758 · 0.592 | 0.780 · 0.663 | 0.580 · 0.326 | 0.565 · 0.197 | 0.740 · 0.478 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.672 [0.653, 0.692] | 0.411 [0.389, 0.439] | 0.706 [0.688, 0.724] | 0.666 · 0.534 | 0.705 · 0.396 | 0.652 · 0.616 | 0.600 · 0.178 | 0.722 · 0.355 |
| **six-head small ResNet, AdamW, UPGrad** | 0.622 [0.606, 0.639] | 0.360 [0.343, 0.383] | 0.677 [0.664, 0.691] | 0.704 · 0.522 | 0.663 · 0.373 | 0.461 · 0.332 | 0.630 · 0.170 | 0.679 · 0.322 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.484 · 0.489 | 0.420 · 0.007 | 0.423 · 0.521 | 0.493 · 0.148 |
| **six-head small ResNet, AdamW, MGDA** | 0.559 · 0.483 | 0.373 · 0.005 | 0.498 · 0.529 | 0.471 · 0.093 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.489 · 0.438 | 0.386 · 0.004 | 0.452 · 0.517 | 0.558 · 0.167 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.472 · 0.438 | 0.436 · 0.008 | 0.487 · 0.449 | 0.487 · 0.121 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.498 · 0.496 | 0.406 · 0.005 | 0.447 · 0.551 | 0.530 · 0.159 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.610 · 0.551 | 0.458 · 0.015 | 0.495 · 0.502 | 0.499 · 0.105 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.491 · 0.470 | 0.406 · 0.005 | 0.474 · 0.552 | 0.551 · 0.148 |
| **six-head small ResNet, AdamW, UPGrad** | 0.454 · 0.432 | 0.337 · 0.005 | 0.451 · 0.518 | 0.506 · 0.136 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.685 [0.669, 0.699] | 0.843 [0.835, 0.852] | 0.749 [0.737, 0.761] | 0.634 · 0.872 | 0.688 · 0.872 | 0.726 · 0.895 | 0.675 · 0.786 | 0.734 · 0.879 |
| **six-head small ResNet, AdamW, MGDA** | 0.677 [0.661, 0.691] | 0.826 [0.813, 0.838] | 0.735 [0.721, 0.748] | 0.677 · 0.818 | 0.689 · 0.845 | 0.755 · 0.904 | 0.631 · 0.770 | 0.680 · 0.828 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.689 [0.671, 0.705] | 0.854 [0.846, 0.862] | 0.757 [0.745, 0.768] | 0.655 · 0.808 | 0.701 · 0.874 | 0.680 · 0.877 | 0.665 · 0.808 | 0.736 · 0.882 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.676 [0.662, 0.691] | 0.821 [0.806, 0.835] | 0.736 [0.721, 0.750] | 0.670 · 0.868 | 0.641 · 0.817 | 0.738 · 0.881 | 0.658 · 0.782 | 0.698 · 0.787 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.677 [0.661, 0.693] | 0.839 [0.828, 0.849] | 0.746 [0.732, 0.759] | 0.635 · 0.843 | 0.665 · 0.865 | 0.727 · 0.912 | 0.692 · 0.787 | 0.708 · 0.872 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.662 [0.646, 0.678] | 0.829 [0.821, 0.838] | 0.734 [0.723, 0.745] | 0.676 · 0.842 | 0.666 · 0.859 | 0.701 · 0.893 | 0.642 · 0.799 | 0.674 · 0.866 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.690 [0.672, 0.708] | 0.834 [0.824, 0.844] | 0.739 [0.725, 0.752] | 0.666 · 0.854 | 0.678 · 0.850 | 0.733 · 0.903 | 0.660 · 0.789 | 0.692 · 0.819 |
| **six-head small ResNet, AdamW, UPGrad** | 0.685 [0.668, 0.701] | 0.849 [0.840, 0.857] | 0.757 [0.743, 0.769] | 0.646 · 0.887 | 0.684 · 0.869 | 0.746 · 0.903 | 0.623 · 0.769 | 0.706 · 0.871 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.488 · 0.515 | 0.539 · 0.945 | 0.511 · 0.373 | 0.496 · 0.719 |
| **six-head small ResNet, AdamW, MGDA** | 0.467 · 0.507 | 0.545 · 0.959 | 0.516 · 0.385 | 0.526 · 0.707 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.510 · 0.568 | 0.494 · 0.976 | 0.513 · 0.414 | 0.503 · 0.697 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.470 · 0.514 | 0.539 · 0.943 | 0.517 · 0.394 | 0.493 · 0.695 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.478 · 0.536 | 0.477 · 0.958 | 0.516 · 0.392 | 0.514 · 0.721 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.479 · 0.515 | 0.492 · 0.960 | 0.508 · 0.434 | 0.464 · 0.656 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.540 · 0.568 | 0.541 · 0.947 | 0.498 · 0.336 | 0.524 · 0.759 |
| **six-head small ResNet, AdamW, UPGrad** | 0.497 · 0.561 | 0.490 · 0.944 | 0.513 · 0.377 | 0.529 · 0.749 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.562 [0.543, 0.581] | 0.644 [0.621, 0.668] | 0.630 [0.613, 0.646] | 0.519 · 0.739 | 0.584 · 0.671 | 0.597 · 0.745 | 0.531 · 0.556 | 0.632 · 0.641 |
| **six-head small ResNet, AdamW, MGDA** | 0.597 [0.579, 0.616] | 0.633 [0.611, 0.660] | 0.632 [0.616, 0.648] | 0.602 · 0.723 | 0.600 · 0.655 | 0.651 · 0.768 | 0.575 · 0.570 | 0.623 · 0.591 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.582 [0.561, 0.602] | 0.646 [0.626, 0.671] | 0.647 [0.630, 0.664] | 0.581 · 0.719 | 0.600 · 0.641 | 0.551 · 0.706 | 0.517 · 0.579 | 0.652 · 0.647 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.591 [0.573, 0.607] | 0.630 [0.608, 0.657] | 0.636 [0.619, 0.653] | 0.592 · 0.737 | 0.582 · 0.653 | 0.633 · 0.752 | 0.549 · 0.600 | 0.637 · 0.598 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.575 [0.556, 0.594] | 0.644 [0.620, 0.670] | 0.636 [0.618, 0.655] | 0.519 · 0.684 | 0.578 · 0.689 | 0.619 · 0.811 | 0.581 · 0.571 | 0.648 · 0.624 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.581 [0.562, 0.601] | 0.612 [0.593, 0.638] | 0.625 [0.610, 0.640] | 0.591 · 0.727 | 0.583 · 0.632 | 0.611 · 0.733 | 0.558 · 0.521 | 0.639 · 0.610 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.605 [0.583, 0.626] | 0.662 [0.638, 0.688] | 0.634 [0.615, 0.652] | 0.628 · 0.774 | 0.601 · 0.623 | 0.629 · 0.778 | 0.531 · 0.603 | 0.601 · 0.577 |
| **six-head small ResNet, AdamW, UPGrad** | 0.595 [0.576, 0.616] | 0.663 [0.637, 0.693] | 0.642 [0.622, 0.662] | 0.601 · 0.766 | 0.578 · 0.637 | 0.633 · 0.759 | 0.522 · 0.547 | 0.612 · 0.590 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.488 · 0.515 | 0.511 · 0.373 | 0.496 · 0.719 |
| **six-head small ResNet, AdamW, MGDA** | 0.467 · 0.507 | 0.516 · 0.385 | 0.526 · 0.707 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.510 · 0.568 | 0.513 · 0.414 | 0.503 · 0.697 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.470 · 0.514 | 0.517 · 0.394 | 0.493 · 0.695 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.478 · 0.536 | 0.516 · 0.392 | 0.514 · 0.721 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.479 · 0.515 | 0.508 · 0.434 | 0.464 · 0.656 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.540 · 0.568 | 0.498 · 0.336 | 0.524 · 0.759 |
| **six-head small ResNet, AdamW, UPGrad** | 0.497 · 0.561 | 0.513 · 0.377 | 0.529 · 0.749 |
