# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.003_wd0.1`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 4, 5; seeds 0–4 on folds 1, 2, 3
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.865 [0.852, 0.878] | 0.933 [0.921, 0.944] | 0.975 [0.971, 0.979] | 0.595 · 0.650 | 0.975 · 0.997 | 1.000 · 1.000 | 0.835 · 0.976 | 0.920 · 0.972 |
| **six-head small ResNet, AdamW, MGDA** | 0.826 [0.810, 0.841] | 0.877 [0.861, 0.894] | 0.936 [0.929, 0.943] | 0.660 · 0.637 | 0.905 · 0.942 | 0.940 · 0.987 | 0.750 · 0.969 | 0.875 · 0.991 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.814 [0.796, 0.831] | 0.819 [0.800, 0.840] | 0.933 [0.924, 0.943] | 0.625 · 0.698 | 0.705 · 0.793 | 0.985 · 1.000 | 0.950 · 0.987 | 0.805 · 0.908 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.802 [0.788, 0.815] | 0.925 [0.916, 0.934] | 0.963 [0.958, 0.968] | 0.295 · 0.439 | 0.905 · 0.975 | 0.995 · 0.999 | 0.825 · 0.939 | 0.990 · 1.000 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.808 [0.791, 0.825] | 0.895 [0.880, 0.911] | 0.957 [0.951, 0.963] | 0.505 · 0.654 | 0.890 · 0.975 | 0.990 · 0.999 | 0.770 · 0.943 | 0.885 · 0.973 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.812 [0.796, 0.827] | 0.920 [0.908, 0.931] | 0.963 [0.957, 0.969] | 0.605 · 0.723 | 0.975 · 0.989 | 0.970 · 0.987 | 0.845 · 0.925 | 0.665 · 0.866 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.711 [0.692, 0.729] | 0.780 [0.764, 0.797] | 0.892 [0.882, 0.902] | 0.635 · 0.657 | 0.885 · 0.955 | 0.969 · 0.987 | 0.510 · 0.765 | 0.555 · 0.745 |
| **six-head small ResNet, AdamW, UPGrad** | 0.849 [0.835, 0.863] | 0.944 [0.937, 0.951] | 0.976 [0.973, 0.979] | 0.430 · 0.717 | 0.980 · 1.000 | 0.995 · 1.000 | 0.910 · 0.978 | 0.930 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.600 [0.588, 0.612] | 0.481 [0.459, 0.509] | 0.653 [0.641, 0.665] | 0.598 · 0.545 | 0.701 · 0.638 | 0.500 · 0.447 | 0.477 · 0.216 | 0.704 · 0.482 |
| **six-head small ResNet, AdamW, MGDA** | 0.629 [0.611, 0.647] | 0.478 [0.457, 0.505] | 0.643 [0.629, 0.658] | 0.649 · 0.524 | 0.618 · 0.638 | 0.495 · 0.471 | 0.587 · 0.272 | 0.695 · 0.417 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.581 [0.562, 0.601] | 0.477 [0.453, 0.506] | 0.633 [0.614, 0.652] | 0.572 · 0.589 | 0.554 · 0.629 | 0.500 · 0.512 | 0.500 · 0.220 | 0.654 · 0.412 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.592 [0.577, 0.606] | 0.464 [0.443, 0.493] | 0.650 [0.637, 0.664] | 0.537 · 0.498 | 0.682 · 0.615 | 0.500 · 0.554 | 0.533 · 0.233 | 0.688 · 0.395 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.584 [0.563, 0.605] | 0.451 [0.430, 0.483] | 0.643 [0.626, 0.660] | 0.512 · 0.474 | 0.693 · 0.635 | 0.519 · 0.568 | 0.518 · 0.222 | 0.624 · 0.449 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.581 [0.563, 0.598] | 0.499 [0.476, 0.523] | 0.636 [0.621, 0.650] | 0.680 · 0.578 | 0.701 · 0.640 | 0.498 · 0.391 | 0.499 · 0.231 | 0.514 · 0.321 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.648 [0.629, 0.665] | 0.514 [0.491, 0.544] | 0.682 [0.668, 0.696] | 0.566 · 0.556 | 0.668 · 0.635 | 0.660 · 0.601 | 0.518 · 0.237 | 0.710 · 0.413 |
| **six-head small ResNet, AdamW, UPGrad** | 0.634 [0.617, 0.650] | 0.480 [0.456, 0.511] | 0.673 [0.657, 0.689] | 0.652 · 0.572 | 0.701 · 0.582 | 0.606 · 0.558 | 0.529 · 0.298 | 0.721 · 0.395 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.514 · 0.491 | 0.431 · 0.532 | 0.494 · 0.105 |
| **six-head small ResNet, AdamW, MGDA** | 0.589 · 0.525 | 0.511 · 0.530 | 0.496 · 0.144 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.596 · 0.537 | 0.422 · 0.532 | 0.510 · 0.122 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.527 · 0.446 | 0.431 · 0.543 | 0.499 · 0.102 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.508 · 0.406 | 0.468 · 0.512 | 0.512 · 0.133 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.512 · 0.514 | 0.427 · 0.573 | 0.425 · 0.086 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.625 · 0.520 | 0.479 · 0.563 | 0.522 · 0.134 |
| **six-head small ResNet, AdamW, UPGrad** | 0.504 · 0.454 | 0.454 · 0.536 | 0.500 · 0.116 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.674 [0.663, 0.685] | 0.456 [0.434, 0.484] | 0.714 [0.704, 0.723] | 0.712 · 0.534 | 0.791 · 0.625 | 0.500 · 0.444 | 0.561 · 0.213 | 0.788 · 0.478 |
| **six-head small ResNet, AdamW, MGDA** | 0.677 [0.660, 0.693] | 0.456 [0.434, 0.485] | 0.721 [0.708, 0.734] | 0.723 · 0.516 | 0.696 · 0.599 | 0.496 · 0.458 | 0.608 · 0.264 | 0.778 · 0.417 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.644 [0.625, 0.661] | 0.460 [0.436, 0.488] | 0.721 [0.706, 0.736] | 0.665 · 0.579 | 0.682 · 0.624 | 0.500 · 0.508 | 0.554 · 0.195 | 0.718 · 0.412 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.649 [0.635, 0.664] | 0.439 [0.418, 0.468] | 0.710 [0.697, 0.722] | 0.632 · 0.472 | 0.776 · 0.603 | 0.500 · 0.550 | 0.612 · 0.222 | 0.716 · 0.389 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.643 [0.622, 0.663] | 0.418 [0.395, 0.451] | 0.702 [0.685, 0.718] | 0.619 · 0.440 | 0.768 · 0.623 | 0.524 · 0.535 | 0.591 · 0.220 | 0.666 · 0.411 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.672 [0.657, 0.686] | 0.488 [0.465, 0.511] | 0.728 [0.716, 0.739] | 0.773 · 0.570 | 0.791 · 0.633 | 0.543 · 0.351 | 0.582 · 0.229 | 0.652 · 0.321 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.681 [0.664, 0.698] | 0.476 [0.452, 0.506] | 0.723 [0.709, 0.736] | 0.563 · 0.524 | 0.736 · 0.620 | 0.684 · 0.591 | 0.540 · 0.209 | 0.775 · 0.409 |
| **six-head small ResNet, AdamW, UPGrad** | 0.703 [0.686, 0.719] | 0.461 [0.436, 0.490] | 0.745 [0.733, 0.757] | 0.726 · 0.565 | 0.787 · 0.568 | 0.631 · 0.535 | 0.625 · 0.284 | 0.777 · 0.363 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.514 · 0.491 | 0.488 · 0.005 | 0.431 · 0.532 | 0.494 · 0.105 |
| **six-head small ResNet, AdamW, MGDA** | 0.589 · 0.525 | 0.470 · 0.006 | 0.511 · 0.530 | 0.496 · 0.144 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.596 · 0.537 | 0.458 · 0.008 | 0.422 · 0.532 | 0.510 · 0.122 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.527 · 0.446 | 0.428 · 0.004 | 0.431 · 0.543 | 0.499 · 0.102 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.508 · 0.406 | 0.468 · 0.005 | 0.468 · 0.512 | 0.512 · 0.133 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.512 · 0.514 | 0.498 · 0.009 | 0.427 · 0.573 | 0.425 · 0.086 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.625 · 0.520 | 0.369 · 0.004 | 0.479 · 0.563 | 0.522 · 0.134 |
| **six-head small ResNet, AdamW, UPGrad** | 0.504 · 0.454 | 0.482 · 0.005 | 0.454 · 0.536 | 0.500 · 0.116 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.688 [0.672, 0.703] | 0.844 [0.835, 0.851] | 0.751 [0.739, 0.762] | 0.683 · 0.875 | 0.684 · 0.868 | 0.738 · 0.905 | 0.677 · 0.797 | 0.694 · 0.873 |
| **six-head small ResNet, AdamW, MGDA** | 0.687 [0.673, 0.702] | 0.834 [0.827, 0.842] | 0.741 [0.730, 0.752] | 0.635 · 0.863 | 0.686 · 0.871 | 0.736 · 0.901 | 0.669 · 0.774 | 0.715 · 0.856 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.666 [0.651, 0.680] | 0.831 [0.820, 0.841] | 0.727 [0.715, 0.738] | 0.651 · 0.878 | 0.629 · 0.870 | 0.760 · 0.908 | 0.650 · 0.802 | 0.696 · 0.871 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.675 [0.661, 0.689] | 0.833 [0.825, 0.842] | 0.737 [0.726, 0.747] | 0.619 · 0.830 | 0.675 · 0.857 | 0.678 · 0.892 | 0.644 · 0.758 | 0.711 · 0.880 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.687 [0.670, 0.704] | 0.843 [0.833, 0.854] | 0.758 [0.745, 0.769] | 0.655 · 0.846 | 0.693 · 0.879 | 0.733 · 0.910 | 0.662 · 0.775 | 0.707 · 0.882 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.658 [0.644, 0.673] | 0.819 [0.809, 0.831] | 0.723 [0.712, 0.735] | 0.661 · 0.858 | 0.685 · 0.863 | 0.665 · 0.885 | 0.640 · 0.801 | 0.643 · 0.722 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.657 [0.644, 0.671] | 0.816 [0.806, 0.828] | 0.729 [0.715, 0.743] | 0.654 · 0.793 | 0.651 · 0.839 | 0.677 · 0.869 | 0.635 · 0.767 | 0.667 · 0.865 |
| **six-head small ResNet, AdamW, UPGrad** | 0.688 [0.674, 0.703] | 0.848 [0.840, 0.857] | 0.756 [0.747, 0.766] | 0.583 · 0.868 | 0.684 · 0.879 | 0.766 · 0.868 | 0.660 · 0.777 | 0.728 · 0.880 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.494 · 0.562 | 0.496 · 0.949 | 0.513 · 0.371 | 0.502 · 0.682 |
| **six-head small ResNet, AdamW, MGDA** | 0.482 · 0.525 | 0.553 · 0.944 | 0.538 · 0.437 | 0.485 · 0.675 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.466 · 0.542 | 0.494 · 0.960 | 0.505 · 0.314 | 0.484 · 0.682 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.521 · 0.593 | 0.527 · 0.953 | 0.516 · 0.342 | 0.496 · 0.691 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.489 · 0.539 | 0.549 · 0.948 | 0.546 · 0.445 | 0.498 · 0.718 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.504 · 0.544 | 0.473 · 0.941 | 0.502 · 0.335 | 0.498 · 0.681 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.499 · 0.568 | 0.514 · 0.933 | 0.490 · 0.357 | 0.491 · 0.690 |
| **six-head small ResNet, AdamW, UPGrad** | 0.499 · 0.523 | 0.492 · 0.951 | 0.555 · 0.466 | 0.509 · 0.717 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.595 [0.577, 0.614] | 0.634 [0.609, 0.659] | 0.632 [0.613, 0.648] | 0.601 · 0.716 | 0.578 · 0.618 | 0.615 · 0.768 | 0.613 · 0.618 | 0.622 · 0.621 |
| **six-head small ResNet, AdamW, MGDA** | 0.589 [0.571, 0.607] | 0.627 [0.610, 0.648] | 0.622 [0.606, 0.638] | 0.564 · 0.710 | 0.566 · 0.625 | 0.625 · 0.736 | 0.554 · 0.532 | 0.649 · 0.635 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.580 [0.561, 0.599] | 0.605 [0.585, 0.634] | 0.605 [0.589, 0.621] | 0.543 · 0.738 | 0.578 · 0.689 | 0.667 · 0.762 | 0.558 · 0.531 | 0.643 · 0.599 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.579 [0.564, 0.594] | 0.632 [0.616, 0.652] | 0.625 [0.610, 0.640] | 0.588 · 0.712 | 0.585 · 0.657 | 0.517 · 0.699 | 0.508 · 0.523 | 0.630 · 0.600 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.596 [0.576, 0.617] | 0.649 [0.627, 0.677] | 0.645 [0.626, 0.663] | 0.582 · 0.712 | 0.601 · 0.669 | 0.624 · 0.774 | 0.548 · 0.533 | 0.644 · 0.658 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.560 [0.542, 0.576] | 0.609 [0.591, 0.633] | 0.611 [0.596, 0.626] | 0.601 · 0.730 | 0.588 · 0.588 | 0.512 · 0.801 | 0.500 · 0.543 | 0.611 · 0.628 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.544 [0.530, 0.558] | 0.620 [0.600, 0.645] | 0.628 [0.609, 0.646] | 0.575 · 0.692 | 0.561 · 0.653 | 0.506 · 0.783 | 0.500 · 0.586 | 0.579 · 0.577 |
| **six-head small ResNet, AdamW, UPGrad** | 0.601 [0.584, 0.618] | 0.648 [0.628, 0.675] | 0.642 [0.629, 0.657] | 0.522 · 0.716 | 0.578 · 0.696 | 0.664 · 0.792 | 0.561 · 0.556 | 0.660 · 0.613 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.494 · 0.562 | 0.513 · 0.371 | 0.502 · 0.682 |
| **six-head small ResNet, AdamW, MGDA** | 0.482 · 0.525 | 0.538 · 0.437 | 0.485 · 0.675 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.466 · 0.542 | 0.505 · 0.314 | 0.484 · 0.682 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.521 · 0.593 | 0.516 · 0.342 | 0.496 · 0.691 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.489 · 0.539 | 0.546 · 0.445 | 0.498 · 0.718 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.504 · 0.544 | 0.502 · 0.335 | 0.498 · 0.681 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.499 · 0.568 | 0.490 · 0.357 | 0.491 · 0.690 |
| **six-head small ResNet, AdamW, UPGrad** | 0.499 · 0.523 | 0.555 · 0.466 | 0.509 · 0.717 |
