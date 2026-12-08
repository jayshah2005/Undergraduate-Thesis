# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.1_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.354 [0.344, 0.364] | 0.442 [0.428, 0.459] | 0.671 [0.660, 0.681] | 0.250 · 0.267 | 0.405 · 0.435 | 0.505 · 0.633 | 0.250 · 0.350 | 0.365 · 0.576 |
| **six-head small ResNet, SGD, MGDA** | 0.844 [0.825, 0.862] | 0.889 [0.873, 0.906] | 0.956 [0.950, 0.962] | 0.680 · 0.748 | 0.860 · 0.932 | 0.940 · 0.938 | 0.935 · 0.969 | 0.805 · 0.949 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.759 [0.742, 0.776] | 0.814 [0.800, 0.831] | 0.923 [0.913, 0.931] | 0.405 · 0.517 | 0.920 · 0.967 | 0.980 · 0.999 | 0.740 · 0.916 | 0.750 · 0.897 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.849 [0.831, 0.866] | 0.916 [0.902, 0.930] | 0.963 [0.956, 0.970] | 0.645 · 0.737 | 0.940 · 0.932 | 0.990 · 0.989 | 0.910 · 0.966 | 0.760 · 0.942 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.855 [0.836, 0.873] | 0.896 [0.879, 0.914] | 0.949 [0.940, 0.958] | 0.640 · 0.632 | 0.895 · 0.978 | 0.995 · 0.999 | 0.855 · 0.934 | 0.890 · 0.960 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.837 [0.823, 0.850] | 0.882 [0.867, 0.896] | 0.939 [0.932, 0.945] | 0.600 · 0.619 | 0.985 · 0.986 | 0.990 · 0.999 | 0.660 · 0.832 | 0.950 · 0.985 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.853 [0.837, 0.870] | 0.864 [0.847, 0.882] | 0.946 [0.939, 0.953] | 0.655 · 0.609 | 0.910 · 0.931 | 0.980 · 0.997 | 0.920 · 0.973 | 0.800 · 0.942 |
| **six-head small ResNet, SGD, UPGrad** | 0.879 [0.864, 0.893] | 0.965 [0.956, 0.973] | 0.986 [0.983, 0.989] | 0.535 · 0.720 | 0.985 · 0.993 | 0.990 · 0.998 | 0.955 · 0.984 | 0.930 · 0.998 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.531 [0.516, 0.546] | 0.384 [0.375, 0.399] | 0.574 [0.562, 0.588] | 0.500 · 0.420 | 0.546 · 0.591 | 0.487 · 0.379 | 0.488 · 0.163 | 0.500 · 0.293 |
| **six-head small ResNet, SGD, MGDA** | 0.623 [0.608, 0.638] | 0.472 [0.456, 0.496] | 0.647 [0.630, 0.663] | 0.608 · 0.531 | 0.699 · 0.643 | 0.500 · 0.540 | 0.500 · 0.274 | 0.575 · 0.387 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.644 [0.626, 0.661] | 0.509 [0.491, 0.536] | 0.705 [0.688, 0.721] | 0.661 · 0.544 | 0.664 · 0.579 | 0.699 · 0.602 | 0.479 · 0.200 | 0.489 · 0.404 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.625 [0.610, 0.640] | 0.394 [0.385, 0.413] | 0.615 [0.601, 0.631] | 0.683 · 0.532 | 0.680 · 0.625 | 0.495 · 0.412 | 0.511 · 0.238 | 0.678 · 0.397 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.637 [0.619, 0.653] | 0.457 [0.435, 0.491] | 0.664 [0.643, 0.683] | 0.518 · 0.401 | 0.701 · 0.605 | 0.681 · 0.458 | 0.561 · 0.350 | 0.669 · 0.389 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.620 [0.601, 0.638] | 0.503 [0.481, 0.530] | 0.680 [0.665, 0.694] | 0.656 · 0.565 | 0.701 · 0.624 | 0.546 · 0.538 | 0.517 · 0.191 | 0.679 · 0.388 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.597 [0.581, 0.612] | 0.522 [0.501, 0.544] | 0.686 [0.670, 0.702] | 0.689 · 0.571 | 0.643 · 0.666 | 0.512 · 0.625 | 0.489 · 0.173 | 0.648 · 0.385 |
| **six-head small ResNet, SGD, UPGrad** | 0.626 [0.615, 0.635] | 0.506 [0.483, 0.531] | 0.670 [0.656, 0.684] | 0.668 · 0.572 | 0.701 · 0.649 | 0.495 · 0.479 | 0.498 · 0.222 | 0.704 · 0.441 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.545 · 0.494 | 0.505 · 0.552 | 0.463 · 0.107 |
| **six-head small ResNet, SGD, MGDA** | 0.595 · 0.557 | 0.542 · 0.524 | 0.523 · 0.120 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.562 · 0.503 | 0.576 · 0.548 | 0.492 · 0.151 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.613 · 0.480 | 0.418 · 0.390 | 0.504 · 0.108 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.507 · 0.482 | 0.517 · 0.542 | 0.498 · 0.103 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.510 · 0.497 | 0.447 · 0.555 | 0.525 · 0.128 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.502 · 0.461 | 0.435 · 0.587 | 0.473 · 0.110 |
| **six-head small ResNet, SGD, UPGrad** | 0.506 · 0.539 | 0.522 · 0.558 | 0.493 · 0.113 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.536 [0.522, 0.551] | 0.291 [0.284, 0.305] | 0.566 [0.555, 0.577] | 0.500 · 0.315 | 0.584 · 0.525 | 0.495 · 0.249 | 0.491 · 0.117 | 0.500 · 0.220 |
| **six-head small ResNet, SGD, MGDA** | 0.624 [0.608, 0.638] | 0.391 [0.374, 0.417] | 0.670 [0.652, 0.685] | 0.582 · 0.422 | 0.725 · 0.561 | 0.500 · 0.533 | 0.500 · 0.258 | 0.603 · 0.349 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.654 [0.637, 0.669] | 0.432 [0.412, 0.458] | 0.732 [0.717, 0.745] | 0.714 · 0.515 | 0.752 · 0.578 | 0.724 · 0.594 | 0.383 · 0.112 | 0.507 · 0.395 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.676 [0.661, 0.690] | 0.374 [0.363, 0.393] | 0.704 [0.690, 0.717] | 0.763 · 0.513 | 0.740 · 0.594 | 0.496 · 0.410 | 0.556 · 0.225 | 0.752 · 0.395 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.687 [0.670, 0.703] | 0.362 [0.344, 0.387] | 0.698 [0.679, 0.716] | 0.563 · 0.314 | 0.776 · 0.591 | 0.655 · 0.289 | 0.642 · 0.344 | 0.738 · 0.385 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.693 [0.676, 0.711] | 0.492 [0.471, 0.519] | 0.761 [0.748, 0.773] | 0.749 · 0.555 | 0.791 · 0.619 | 0.559 · 0.535 | 0.600 · 0.190 | 0.764 · 0.384 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.641 [0.626, 0.655] | 0.379 [0.368, 0.396] | 0.726 [0.712, 0.739] | 0.776 · 0.565 | 0.754 · 0.657 | 0.514 · 0.620 | 0.464 · 0.109 | 0.709 · 0.384 |
| **six-head small ResNet, SGD, UPGrad** | 0.622 [0.610, 0.634] | 0.314 [0.303, 0.333] | 0.629 [0.611, 0.646] | 0.749 · 0.555 | 0.629 · 0.317 | 0.447 · 0.287 | 0.533 · 0.193 | 0.689 · 0.259 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.545 · 0.494 | 0.293 · 0.006 | 0.505 · 0.552 | 0.463 · 0.107 |
| **six-head small ResNet, SGD, MGDA** | 0.595 · 0.557 | 0.369 · 0.005 | 0.542 · 0.524 | 0.523 · 0.120 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.562 · 0.503 | 0.384 · 0.005 | 0.576 · 0.548 | 0.492 · 0.151 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.613 · 0.480 | 0.474 · 0.005 | 0.418 · 0.390 | 0.504 · 0.108 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.507 · 0.482 | 0.849 · 0.031 | 0.517 · 0.542 | 0.498 · 0.103 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.510 · 0.497 | 0.498 · 0.006 | 0.447 · 0.555 | 0.525 · 0.128 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.502 · 0.461 | 0.414 · 0.004 | 0.435 · 0.587 | 0.473 · 0.110 |
| **six-head small ResNet, SGD, UPGrad** | 0.506 · 0.539 | 0.301 · 0.006 | 0.522 · 0.558 | 0.493 · 0.113 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.549 [0.541, 0.558] | 0.681 [0.669, 0.694] | 0.554 [0.543, 0.565] | 0.500 · 0.711 | 0.547 · 0.821 | 0.633 · 0.880 | 0.517 · 0.648 | 0.500 · 0.580 |
| **six-head small ResNet, SGD, MGDA** | 0.652 [0.631, 0.672] | 0.819 [0.807, 0.832] | 0.727 [0.711, 0.741] | 0.647 · 0.851 | 0.660 · 0.835 | 0.728 · 0.916 | 0.637 · 0.743 | 0.601 · 0.788 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.634 [0.619, 0.648] | 0.818 [0.806, 0.831] | 0.720 [0.707, 0.733] | 0.526 · 0.804 | 0.687 · 0.782 | 0.544 · 0.860 | 0.648 · 0.755 | 0.687 · 0.862 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.675 [0.658, 0.692] | 0.843 [0.833, 0.852] | 0.743 [0.731, 0.755] | 0.678 · 0.864 | 0.695 · 0.864 | 0.653 · 0.863 | 0.660 · 0.773 | 0.705 · 0.882 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.667 [0.651, 0.683] | 0.833 [0.822, 0.844] | 0.744 [0.729, 0.758] | 0.638 · 0.817 | 0.644 · 0.854 | 0.647 · 0.883 | 0.652 · 0.776 | 0.702 · 0.850 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.678 [0.666, 0.689] | 0.840 [0.831, 0.848] | 0.745 [0.734, 0.756] | 0.546 · 0.806 | 0.681 · 0.869 | 0.759 · 0.881 | 0.652 · 0.791 | 0.700 · 0.867 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.671 [0.659, 0.682] | 0.818 [0.809, 0.827] | 0.705 [0.694, 0.715] | 0.665 · 0.835 | 0.671 · 0.871 | 0.670 · 0.773 | 0.662 · 0.780 | 0.708 · 0.858 |
| **six-head small ResNet, SGD, UPGrad** | 0.673 [0.658, 0.687] | 0.822 [0.807, 0.836] | 0.729 [0.717, 0.741] | 0.598 · 0.830 | 0.677 · 0.842 | 0.683 · 0.872 | 0.673 · 0.778 | 0.689 · 0.858 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.513 · 0.538 | 0.529 · 0.962 | 0.507 · 0.320 | 0.523 · 0.712 |
| **six-head small ResNet, SGD, MGDA** | 0.493 · 0.573 | 0.633 · 0.953 | 0.468 · 0.374 | 0.550 · 0.738 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.509 · 0.540 | 0.545 · 0.942 | 0.509 · 0.423 | 0.502 · 0.689 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.471 · 0.507 | 0.473 · 0.965 | 0.523 · 0.475 | 0.538 · 0.710 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.505 · 0.554 | 0.456 · 0.956 | 0.541 · 0.462 | 0.518 · 0.733 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.476 · 0.541 | 0.490 · 0.948 | 0.582 · 0.473 | 0.536 · 0.695 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.485 · 0.536 | 0.531 · 0.951 | 0.511 · 0.341 | 0.443 · 0.670 |
| **six-head small ResNet, SGD, UPGrad** | 0.511 · 0.581 | 0.533 · 0.955 | 0.499 · 0.392 | 0.488 · 0.690 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.514 [0.511, 0.518] | 0.525 [0.519, 0.533] | 0.513 [0.506, 0.520] | 0.500 · 0.687 | 0.500 · 0.585 | 0.512 · 0.712 | 0.500 · 0.442 | 0.500 · 0.447 |
| **six-head small ResNet, SGD, MGDA** | 0.581 [0.559, 0.604] | 0.651 [0.630, 0.676] | 0.634 [0.615, 0.652] | 0.560 · 0.703 | 0.618 · 0.666 | 0.706 · 0.805 | 0.505 · 0.491 | 0.536 · 0.579 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.563 [0.546, 0.580] | 0.611 [0.589, 0.638] | 0.596 [0.579, 0.613] | 0.527 · 0.654 | 0.578 · 0.621 | 0.481 · 0.656 | 0.505 · 0.494 | 0.618 · 0.566 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.577 [0.557, 0.597] | 0.629 [0.608, 0.654] | 0.630 [0.614, 0.646] | 0.600 · 0.722 | 0.563 · 0.634 | 0.563 · 0.616 | 0.552 · 0.572 | 0.631 · 0.655 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.575 [0.556, 0.593] | 0.652 [0.632, 0.676] | 0.644 [0.625, 0.663] | 0.600 · 0.736 | 0.610 · 0.638 | 0.493 · 0.681 | 0.508 · 0.576 | 0.589 · 0.621 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.587 [0.573, 0.600] | 0.630 [0.614, 0.651] | 0.630 [0.614, 0.646] | 0.495 · 0.664 | 0.577 · 0.638 | 0.662 · 0.734 | 0.501 · 0.582 | 0.640 · 0.614 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.570 [0.558, 0.583] | 0.596 [0.579, 0.620] | 0.575 [0.562, 0.589] | 0.592 · 0.706 | 0.574 · 0.655 | 0.505 · 0.456 | 0.562 · 0.525 | 0.651 · 0.601 |
| **six-head small ResNet, SGD, UPGrad** | 0.578 [0.562, 0.595] | 0.634 [0.613, 0.659] | 0.626 [0.611, 0.641] | 0.572 · 0.722 | 0.570 · 0.623 | 0.553 · 0.803 | 0.537 · 0.548 | 0.593 · 0.596 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.513 · 0.538 | 0.507 · 0.320 | 0.523 · 0.712 |
| **six-head small ResNet, SGD, MGDA** | 0.493 · 0.573 | 0.468 · 0.374 | 0.550 · 0.738 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.509 · 0.540 | 0.509 · 0.423 | 0.502 · 0.689 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.471 · 0.507 | 0.523 · 0.475 | 0.538 · 0.710 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.505 · 0.554 | 0.541 · 0.462 | 0.518 · 0.733 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.476 · 0.541 | 0.582 · 0.473 | 0.536 · 0.695 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.485 · 0.536 | 0.511 · 0.341 | 0.443 · 0.670 |
| **six-head small ResNet, SGD, UPGrad** | 0.511 · 0.581 | 0.499 · 0.392 | 0.488 · 0.690 |
