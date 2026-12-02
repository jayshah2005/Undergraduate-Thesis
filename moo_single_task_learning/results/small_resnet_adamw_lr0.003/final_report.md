# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_lr0.003`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.895 [0.883, 0.908] | 0.966 [0.960, 0.972] | 0.984 [0.980, 0.987] | 0.545 · 0.678 | 0.975 · 0.993 | 1.000 · 1.000 | 0.975 · 0.990 | 0.980 · 1.000 |
| **six-head small ResNet, AdamW, MGDA** | 0.864 [0.848, 0.881] | 0.893 [0.880, 0.906] | 0.938 [0.932, 0.945] | 0.655 · 0.604 | 0.840 · 0.917 | 0.980 · 0.996 | 0.925 · 0.983 | 0.920 · 0.985 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.873 [0.858, 0.888] | 0.897 [0.881, 0.914] | 0.961 [0.954, 0.967] | 0.655 · 0.711 | 0.945 · 0.977 | 0.965 · 0.982 | 0.950 · 0.988 | 0.850 · 0.899 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.772 [0.757, 0.787] | 0.875 [0.865, 0.886] | 0.944 [0.939, 0.949] | 0.310 · 0.461 | 0.965 · 0.973 | 0.990 · 0.999 | 0.770 · 0.947 | 0.830 · 0.956 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.840 [0.824, 0.856] | 0.899 [0.885, 0.912] | 0.944 [0.937, 0.951] | 0.525 · 0.693 | 0.840 · 0.973 | 0.969 · 0.984 | 0.875 · 0.958 | 0.990 · 0.998 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.633 [0.616, 0.652] | 0.502 [0.479, 0.529] | 0.680 [0.666, 0.695] | 0.508 · 0.485 | 0.709 · 0.647 | 0.622 · 0.564 | 0.587 · 0.253 | 0.713 · 0.428 |
| **six-head small ResNet, AdamW, MGDA** | 0.575 [0.553, 0.598] | 0.473 [0.445, 0.507] | 0.639 [0.617, 0.660] | 0.530 · 0.494 | 0.668 · 0.638 | 0.500 · 0.490 | 0.534 · 0.264 | 0.673 · 0.419 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.612 [0.596, 0.628] | 0.501 [0.483, 0.523] | 0.671 [0.657, 0.685] | 0.655 · 0.543 | 0.697 · 0.641 | 0.519 · 0.425 | 0.503 · 0.183 | 0.706 · 0.435 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.642 [0.623, 0.662] | 0.465 [0.446, 0.492] | 0.663 [0.643, 0.683] | 0.564 · 0.459 | 0.701 · 0.636 | 0.556 · 0.493 | 0.573 · 0.293 | 0.694 · 0.376 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.581 [0.570, 0.592] | 0.452 [0.428, 0.482] | 0.628 [0.612, 0.642] | 0.496 · 0.441 | 0.693 · 0.631 | 0.500 · 0.581 | 0.524 · 0.235 | 0.690 · 0.444 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.536 · 0.502 | 0.497 · 0.562 | 0.511 · 0.117 |
| **six-head small ResNet, AdamW, MGDA** | 0.459 · 0.426 | 0.493 · 0.572 | 0.492 · 0.110 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.506 · 0.460 | 0.427 · 0.564 | 0.514 · 0.149 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.604 · 0.474 | 0.488 · 0.514 | 0.502 · 0.120 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.501 · 0.380 | 0.434 · 0.529 | 0.536 · 0.108 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.706 [0.690, 0.724] | 0.482 [0.457, 0.508] | 0.753 [0.741, 0.765] | 0.662 · 0.472 | 0.747 · 0.633 | 0.650 · 0.560 | 0.657 · 0.223 | 0.798 · 0.427 |
| **six-head small ResNet, AdamW, MGDA** | 0.628 [0.608, 0.649] | 0.451 [0.425, 0.485] | 0.718 [0.700, 0.736] | 0.586 · 0.462 | 0.733 · 0.617 | 0.500 · 0.382 | 0.602 · 0.263 | 0.746 · 0.413 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.655 [0.639, 0.670] | 0.405 [0.389, 0.432] | 0.711 [0.696, 0.725] | 0.692 · 0.518 | 0.648 · 0.419 | 0.542 · 0.421 | 0.601 · 0.182 | 0.790 · 0.428 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.693 [0.674, 0.710] | 0.431 [0.409, 0.459] | 0.718 [0.700, 0.736] | 0.621 · 0.423 | 0.791 · 0.621 | 0.575 · 0.486 | 0.609 · 0.292 | 0.767 · 0.367 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.634 [0.622, 0.645] | 0.395 [0.372, 0.428] | 0.685 [0.670, 0.698] | 0.524 · 0.321 | 0.783 · 0.620 | 0.500 · 0.563 | 0.615 · 0.230 | 0.743 · 0.432 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.536 · 0.502 | 0.458 · 0.005 | 0.497 · 0.562 | 0.511 · 0.117 |
| **six-head small ResNet, AdamW, MGDA** | 0.459 · 0.426 | 0.472 · 0.013 | 0.493 · 0.572 | 0.492 · 0.110 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.506 · 0.460 | 0.386 · 0.006 | 0.427 · 0.564 | 0.514 · 0.149 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.604 · 0.474 | 0.452 · 0.004 | 0.488 · 0.514 | 0.502 · 0.120 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.501 · 0.380 | 0.398 · 0.005 | 0.434 · 0.529 | 0.536 · 0.108 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.686 [0.671, 0.702] | 0.847 [0.840, 0.855] | 0.758 [0.748, 0.768] | 0.604 · 0.863 | 0.680 · 0.820 | 0.725 · 0.910 | 0.665 · 0.793 | 0.718 · 0.884 |
| **six-head small ResNet, AdamW, MGDA** | 0.681 [0.666, 0.695] | 0.835 [0.826, 0.844] | 0.740 [0.728, 0.752] | 0.670 · 0.834 | 0.657 · 0.860 | 0.754 · 0.907 | 0.683 · 0.779 | 0.673 · 0.878 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.697 [0.685, 0.709] | 0.826 [0.816, 0.837] | 0.732 [0.721, 0.743] | 0.598 · 0.831 | 0.684 · 0.854 | 0.773 · 0.908 | 0.688 · 0.766 | 0.716 · 0.867 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.677 [0.662, 0.693] | 0.841 [0.833, 0.850] | 0.739 [0.727, 0.751] | 0.559 · 0.851 | 0.677 · 0.868 | 0.662 · 0.841 | 0.667 · 0.791 | 0.741 · 0.867 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.673 [0.657, 0.689] | 0.838 [0.826, 0.850] | 0.746 [0.731, 0.761] | 0.616 · 0.869 | 0.679 · 0.850 | 0.767 · 0.902 | 0.660 · 0.787 | 0.646 · 0.837 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.513 · 0.617 | 0.498 · 0.953 | 0.532 · 0.425 | 0.493 · 0.692 |
| **six-head small ResNet, AdamW, MGDA** | 0.445 · 0.510 | 0.498 · 0.963 | 0.519 · 0.435 | 0.531 · 0.695 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.492 · 0.531 | 0.494 · 0.941 | 0.534 · 0.382 | 0.525 · 0.713 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.552 · 0.615 | 0.496 · 0.947 | 0.532 · 0.388 | 0.464 · 0.703 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.498 · 0.545 | 0.545 · 0.957 | 0.523 · 0.384 | 0.507 · 0.757 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.600 [0.580, 0.619] | 0.649 [0.631, 0.670] | 0.649 [0.635, 0.663] | 0.569 · 0.707 | 0.571 · 0.623 | 0.611 · 0.765 | 0.547 · 0.603 | 0.646 · 0.629 |
| **six-head small ResNet, AdamW, MGDA** | 0.586 [0.568, 0.603] | 0.632 [0.611, 0.653] | 0.629 [0.612, 0.645] | 0.587 · 0.729 | 0.554 · 0.657 | 0.646 · 0.764 | 0.567 · 0.533 | 0.629 · 0.642 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.618 [0.604, 0.633] | 0.634 [0.616, 0.656] | 0.620 [0.605, 0.634] | 0.560 · 0.689 | 0.578 · 0.646 | 0.696 · 0.805 | 0.574 · 0.531 | 0.648 · 0.629 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.587 [0.569, 0.605] | 0.624 [0.600, 0.654] | 0.610 [0.592, 0.627] | 0.536 · 0.684 | 0.571 · 0.619 | 0.555 · 0.592 | 0.516 · 0.566 | 0.648 · 0.590 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.602 [0.584, 0.621] | 0.637 [0.609, 0.670] | 0.637 [0.615, 0.658] | 0.570 · 0.744 | 0.585 · 0.650 | 0.694 · 0.770 | 0.556 · 0.579 | 0.608 · 0.506 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.513 · 0.617 | 0.532 · 0.425 | 0.493 · 0.692 |
| **six-head small ResNet, AdamW, MGDA** | 0.445 · 0.510 | 0.519 · 0.435 | 0.531 · 0.695 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.492 · 0.531 | 0.534 · 0.382 | 0.525 · 0.713 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.552 · 0.615 | 0.532 · 0.388 | 0.464 · 0.703 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.498 · 0.545 | 0.523 · 0.384 | 0.507 · 0.757 |
