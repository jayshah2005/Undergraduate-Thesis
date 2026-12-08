# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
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
| **six-head small ResNet, SGD, LS** | 0.478 [0.462, 0.494] | 0.536 [0.524, 0.553] | 0.769 [0.759, 0.779] | 0.270 · 0.387 | 0.475 · 0.478 | 0.820 · 0.936 | 0.450 · 0.561 | 0.375 · 0.658 |
| **six-head small ResNet, SGD, MGDA** | 0.846 [0.829, 0.864] | 0.863 [0.848, 0.882] | 0.946 [0.937, 0.955] | 0.610 · 0.709 | 0.935 · 0.977 | 0.970 · 0.995 | 0.895 · 0.936 | 0.820 · 0.948 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.873 [0.857, 0.888] | 0.875 [0.858, 0.892] | 0.942 [0.934, 0.950] | 0.590 · 0.625 | 0.965 · 0.991 | 0.990 · 0.999 | 0.955 · 0.988 | 0.865 · 0.934 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.876 [0.861, 0.891] | 0.914 [0.902, 0.927] | 0.952 [0.944, 0.959] | 0.625 · 0.672 | 0.945 · 0.980 | 0.949 · 0.996 | 0.880 · 0.945 | 0.980 · 0.997 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.859 [0.842, 0.875] | 0.897 [0.876, 0.920] | 0.952 [0.943, 0.962] | 0.640 · 0.760 | 0.985 · 0.991 | 0.995 · 0.997 | 0.830 · 0.861 | 0.845 · 0.956 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.869 [0.854, 0.884] | 0.876 [0.863, 0.890] | 0.951 [0.943, 0.959] | 0.600 · 0.635 | 0.980 · 0.989 | 0.985 · 1.000 | 0.925 · 0.939 | 0.855 · 0.960 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.855 [0.841, 0.869] | 0.888 [0.874, 0.902] | 0.937 [0.930, 0.945] | 0.645 · 0.622 | 0.980 · 0.987 | 0.990 · 0.999 | 0.755 · 0.875 | 0.905 · 0.962 |
| **six-head small ResNet, SGD, UPGrad** | 0.877 [0.861, 0.893] | 0.957 [0.947, 0.967] | 0.983 [0.979, 0.987] | 0.550 · 0.712 | 0.980 · 0.998 | 0.975 · 0.993 | 0.920 · 0.948 | 0.960 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.552 [0.552, 0.552] | 0.389 [0.369, 0.414] | 0.549 [0.539, 0.558] | 0.500 · 0.398 | 0.500 · 0.574 | 0.500 · 0.316 | 0.500 · 0.169 | 0.500 · 0.293 |
| **six-head small ResNet, SGD, MGDA** | 0.572 [0.554, 0.591] | 0.470 [0.450, 0.498] | 0.622 [0.604, 0.639] | 0.615 · 0.580 | 0.618 · 0.545 | 0.500 · 0.530 | 0.527 · 0.210 | 0.486 · 0.315 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.648 [0.634, 0.662] | 0.490 [0.466, 0.523] | 0.706 [0.692, 0.719] | 0.675 · 0.603 | 0.693 · 0.590 | 0.500 · 0.465 | 0.500 · 0.228 | 0.670 · 0.435 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.623 [0.609, 0.637] | 0.476 [0.457, 0.501] | 0.673 [0.660, 0.685] | 0.692 · 0.556 | 0.709 · 0.537 | 0.500 · 0.446 | 0.485 · 0.251 | 0.669 · 0.382 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.597 [0.583, 0.610] | 0.436 [0.415, 0.463] | 0.628 [0.611, 0.645] | 0.498 · 0.466 | 0.684 · 0.644 | 0.536 · 0.563 | 0.506 · 0.209 | 0.630 · 0.416 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.605 [0.591, 0.618] | 0.455 [0.436, 0.481] | 0.659 [0.643, 0.674] | 0.658 · 0.501 | 0.691 · 0.604 | 0.500 · 0.643 | 0.529 · 0.227 | 0.705 · 0.460 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.604 [0.589, 0.619] | 0.470 [0.452, 0.496] | 0.649 [0.632, 0.665] | 0.533 · 0.531 | 0.695 · 0.632 | 0.500 · 0.496 | 0.506 · 0.265 | 0.682 · 0.435 |
| **six-head small ResNet, SGD, UPGrad** | 0.577 [0.559, 0.593] | 0.483 [0.460, 0.510] | 0.644 [0.631, 0.656] | 0.547 · 0.527 | 0.626 · 0.635 | 0.464 · 0.407 | 0.582 · 0.261 | 0.698 · 0.439 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.601 · 0.503 | 0.546 · 0.531 | 0.487 · 0.106 |
| **six-head small ResNet, SGD, MGDA** | 0.593 · 0.557 | 0.450 · 0.505 | 0.474 · 0.120 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.610 · 0.520 | 0.537 · 0.500 | 0.500 · 0.155 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.562 · 0.484 | 0.427 · 0.521 | 0.517 · 0.163 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.585 · 0.442 | 0.435 · 0.486 | 0.530 · 0.105 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.500 · 0.419 | 0.434 · 0.493 | 0.491 · 0.129 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.602 · 0.501 | 0.423 · 0.511 | 0.499 · 0.108 |
| **six-head small ResNet, SGD, UPGrad** | 0.447 · 0.399 | 0.508 · 0.575 | 0.495 · 0.107 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.546 [0.545, 0.547] | 0.277 [0.266, 0.297] | 0.531 [0.521, 0.541] | 0.500 · 0.336 | 0.504 · 0.312 | 0.500 · 0.269 | 0.500 · 0.125 | 0.500 · 0.220 |
| **six-head small ResNet, SGD, MGDA** | 0.636 [0.619, 0.653] | 0.451 [0.431, 0.480] | 0.707 [0.692, 0.722] | 0.738 · 0.577 | 0.682 · 0.533 | 0.500 · 0.488 | 0.559 · 0.195 | 0.604 · 0.312 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.668 [0.652, 0.682] | 0.447 [0.423, 0.481] | 0.758 [0.746, 0.770] | 0.755 · 0.589 | 0.779 · 0.586 | 0.395 · 0.267 | 0.500 · 0.226 | 0.732 · 0.434 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.669 [0.655, 0.683] | 0.438 [0.418, 0.463] | 0.718 [0.704, 0.731] | 0.744 · 0.528 | 0.773 · 0.521 | 0.500 · 0.338 | 0.534 · 0.212 | 0.736 · 0.379 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.596 [0.580, 0.611] | 0.350 [0.329, 0.381] | 0.635 [0.618, 0.652] | 0.510 · 0.363 | 0.636 · 0.467 | 0.441 · 0.269 | 0.551 · 0.194 | 0.705 · 0.413 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.677 [0.664, 0.688] | 0.445 [0.428, 0.471] | 0.755 [0.744, 0.766] | 0.753 · 0.484 | 0.770 · 0.603 | 0.500 · 0.635 | 0.625 · 0.223 | 0.785 · 0.458 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.664 [0.649, 0.677] | 0.455 [0.439, 0.483] | 0.736 [0.722, 0.750] | 0.653 · 0.519 | 0.765 · 0.618 | 0.500 · 0.485 | 0.556 · 0.227 | 0.762 · 0.435 |
| **six-head small ResNet, SGD, UPGrad** | 0.625 [0.609, 0.641] | 0.429 [0.403, 0.462] | 0.703 [0.689, 0.716] | 0.650 · 0.466 | 0.658 · 0.610 | 0.429 · 0.306 | 0.647 · 0.258 | 0.773 · 0.436 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.601 · 0.503 | 0.201 · 0.004 | 0.546 · 0.531 | 0.487 · 0.106 |
| **six-head small ResNet, SGD, MGDA** | 0.593 · 0.557 | 0.454 · 0.011 | 0.450 · 0.505 | 0.474 · 0.120 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.610 · 0.520 | 0.932 · 0.059 | 0.537 · 0.500 | 0.500 · 0.155 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.562 · 0.484 | 0.450 · 0.012 | 0.427 · 0.521 | 0.517 · 0.163 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.585 · 0.442 | 0.765 · 0.009 | 0.435 · 0.486 | 0.530 · 0.105 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.500 · 0.419 | 0.498 · 0.005 | 0.434 · 0.493 | 0.491 · 0.129 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.602 · 0.501 | 0.470 · 0.004 | 0.423 · 0.511 | 0.499 · 0.108 |
| **six-head small ResNet, SGD, UPGrad** | 0.447 · 0.399 | 0.436 · 0.012 | 0.508 · 0.575 | 0.495 · 0.107 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.566 [0.550, 0.582] | 0.698 [0.682, 0.713] | 0.583 [0.569, 0.596] | 0.639 · 0.838 | 0.533 · 0.695 | 0.675 · 0.776 | 0.500 · 0.639 | 0.500 · 0.580 |
| **six-head small ResNet, SGD, MGDA** | 0.676 [0.658, 0.693] | 0.826 [0.813, 0.839] | 0.728 [0.714, 0.743] | 0.676 · 0.863 | 0.699 · 0.869 | 0.714 · 0.831 | 0.633 · 0.748 | 0.642 · 0.809 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.679 [0.663, 0.695] | 0.846 [0.838, 0.854] | 0.755 [0.746, 0.765] | 0.584 · 0.835 | 0.607 · 0.838 | 0.771 · 0.916 | 0.673 · 0.788 | 0.720 · 0.878 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.677 [0.665, 0.691] | 0.845 [0.836, 0.854] | 0.745 [0.734, 0.756] | 0.622 · 0.830 | 0.688 · 0.847 | 0.791 · 0.910 | 0.665 · 0.779 | 0.667 · 0.863 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.664 [0.650, 0.678] | 0.810 [0.798, 0.824] | 0.704 [0.690, 0.717] | 0.579 · 0.790 | 0.696 · 0.861 | 0.657 · 0.799 | 0.644 · 0.765 | 0.683 · 0.861 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.675 [0.659, 0.690] | 0.838 [0.828, 0.847] | 0.744 [0.731, 0.756] | 0.573 · 0.827 | 0.678 · 0.875 | 0.703 · 0.875 | 0.677 · 0.803 | 0.693 · 0.860 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.668 [0.654, 0.682] | 0.832 [0.825, 0.840] | 0.732 [0.722, 0.742] | 0.603 · 0.844 | 0.684 · 0.871 | 0.751 · 0.848 | 0.652 · 0.814 | 0.619 · 0.832 |
| **six-head small ResNet, SGD, UPGrad** | 0.661 [0.644, 0.680] | 0.843 [0.833, 0.854] | 0.746 [0.731, 0.760] | 0.556 · 0.844 | 0.682 · 0.880 | 0.716 · 0.882 | 0.627 · 0.758 | 0.678 · 0.880 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.493 · 0.535 | 0.577 · 0.984 | 0.512 · 0.349 | 0.597 · 0.746 |
| **six-head small ResNet, SGD, MGDA** | 0.500 · 0.530 | 0.615 · 0.954 | 0.527 · 0.394 | 0.544 · 0.739 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.524 · 0.555 | 0.494 · 0.955 | 0.521 · 0.453 | 0.501 · 0.722 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.468 · 0.503 | 0.492 · 0.961 | 0.563 · 0.483 | 0.495 · 0.756 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.531 · 0.565 | 0.531 · 0.953 | 0.569 · 0.397 | 0.504 · 0.681 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.524 · 0.545 | 0.496 · 0.964 | 0.505 · 0.414 | 0.485 · 0.704 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.504 · 0.566 | 0.477 · 0.944 | 0.499 · 0.349 | 0.543 · 0.721 |
| **six-head small ResNet, SGD, UPGrad** | 0.506 · 0.543 | 0.490 · 0.962 | 0.532 · 0.411 | 0.519 · 0.710 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.544 [0.524, 0.562] | 0.548 [0.535, 0.568] | 0.558 [0.545, 0.572] | 0.590 · 0.714 | 0.491 · 0.575 | 0.676 · 0.621 | 0.500 · 0.515 | 0.500 · 0.447 |
| **six-head small ResNet, SGD, MGDA** | 0.576 [0.556, 0.594] | 0.634 [0.608, 0.663] | 0.613 [0.592, 0.633] | 0.589 · 0.736 | 0.590 · 0.656 | 0.658 · 0.717 | 0.475 · 0.484 | 0.545 · 0.543 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.603 [0.584, 0.622] | 0.651 [0.636, 0.669] | 0.642 [0.628, 0.657] | 0.557 · 0.732 | 0.464 · 0.534 | 0.706 · 0.776 | 0.568 · 0.555 | 0.667 · 0.646 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.581 [0.565, 0.597] | 0.654 [0.632, 0.679] | 0.631 [0.616, 0.646] | 0.512 · 0.630 | 0.584 · 0.623 | 0.712 · 0.790 | 0.562 · 0.573 | 0.608 · 0.596 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.583 [0.567, 0.598] | 0.601 [0.581, 0.628] | 0.588 [0.572, 0.603] | 0.569 · 0.688 | 0.607 · 0.634 | 0.501 · 0.540 | 0.507 · 0.535 | 0.654 · 0.624 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.588 [0.568, 0.606] | 0.633 [0.616, 0.652] | 0.626 [0.607, 0.643] | 0.549 · 0.691 | 0.576 · 0.662 | 0.564 · 0.654 | 0.567 · 0.562 | 0.612 · 0.542 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.586 [0.569, 0.601] | 0.631 [0.614, 0.653] | 0.616 [0.602, 0.629] | 0.568 · 0.688 | 0.578 · 0.686 | 0.668 · 0.772 | 0.500 · 0.606 | 0.572 · 0.486 |
| **six-head small ResNet, SGD, UPGrad** | 0.587 [0.565, 0.607] | 0.626 [0.602, 0.654] | 0.631 [0.609, 0.650] | 0.531 · 0.676 | 0.582 · 0.675 | 0.637 · 0.662 | 0.483 · 0.496 | 0.636 · 0.642 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.493 · 0.535 | 0.512 · 0.349 | 0.597 · 0.746 |
| **six-head small ResNet, SGD, MGDA** | 0.500 · 0.530 | 0.527 · 0.394 | 0.544 · 0.739 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.524 · 0.555 | 0.521 · 0.453 | 0.501 · 0.722 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.468 · 0.503 | 0.563 · 0.483 | 0.495 · 0.756 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.531 · 0.565 | 0.569 · 0.397 | 0.504 · 0.681 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.524 · 0.545 | 0.505 · 0.414 | 0.485 · 0.704 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.504 · 0.566 | 0.499 · 0.349 | 0.543 · 0.721 |
| **six-head small ResNet, SGD, UPGrad** | 0.506 · 0.543 | 0.532 · 0.411 | 0.519 · 0.710 |
