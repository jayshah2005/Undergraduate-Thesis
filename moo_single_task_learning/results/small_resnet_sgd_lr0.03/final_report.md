# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.03`.

**What finished.**

- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.858 [0.842, 0.873] | 0.828 [0.815, 0.841] | 0.920 [0.914, 0.925] | 0.700 · 0.597 | 0.890 · 0.947 | 0.985 · 0.998 | 0.840 · 0.944 | 0.875 · 0.959 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.830 [0.817, 0.842] | 0.899 [0.887, 0.909] | 0.948 [0.941, 0.953] | 0.500 · 0.477 | 0.965 · 0.985 | 0.995 · 1.000 | 0.835 · 0.968 | 0.855 · 0.967 |
| **six-head small ResNet, SGD, UPGrad** | 0.908 [0.896, 0.920] | 0.959 [0.952, 0.965] | 0.978 [0.975, 0.981] | 0.645 · 0.670 | 0.985 · 0.993 | 0.985 · 0.998 | 0.985 · 0.992 | 0.940 · 0.998 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.624 [0.609, 0.638] | 0.498 [0.473, 0.525] | 0.657 [0.642, 0.670] | 0.651 · 0.607 | 0.693 · 0.624 | 0.500 · 0.447 | 0.511 · 0.219 | 0.691 · 0.382 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.626 [0.610, 0.642] | 0.498 [0.472, 0.528] | 0.680 [0.665, 0.694] | 0.679 · 0.560 | 0.709 · 0.653 | 0.516 · 0.509 | 0.474 · 0.225 | 0.675 · 0.438 |
| **six-head small ResNet, SGD, UPGrad** | 0.616 [0.600, 0.631] | 0.488 [0.468, 0.514] | 0.675 [0.661, 0.689] | 0.674 · 0.579 | 0.686 · 0.588 | 0.530 · 0.506 | 0.537 · 0.268 | 0.679 · 0.419 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.600 · 0.480 | 0.426 · 0.578 | 0.521 · 0.134 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.511 · 0.511 | 0.504 · 0.543 | 0.493 · 0.106 |
| **six-head small ResNet, SGD, UPGrad** | 0.492 · 0.461 | 0.428 · 0.526 | 0.513 · 0.122 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.685 [0.671, 0.698] | 0.488 [0.463, 0.514] | 0.746 [0.735, 0.756] | 0.749 · 0.603 | 0.783 · 0.609 | 0.500 · 0.445 | 0.559 · 0.211 | 0.768 · 0.382 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.682 [0.667, 0.697] | 0.478 [0.453, 0.510] | 0.746 [0.731, 0.759] | 0.749 · 0.536 | 0.795 · 0.640 | 0.528 · 0.487 | 0.533 · 0.221 | 0.735 · 0.424 |
| **six-head small ResNet, SGD, UPGrad** | 0.672 [0.657, 0.688] | 0.438 [0.416, 0.463] | 0.727 [0.714, 0.738] | 0.769 · 0.571 | 0.775 · 0.575 | 0.549 · 0.502 | 0.627 · 0.262 | 0.668 · 0.290 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.600 · 0.480 | 0.500 · 0.005 | 0.426 · 0.578 | 0.521 · 0.134 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.511 · 0.511 | 0.476 · 0.005 | 0.504 · 0.543 | 0.493 · 0.106 |
| **six-head small ResNet, SGD, UPGrad** | 0.492 · 0.461 | 0.436 · 0.004 | 0.428 · 0.526 | 0.513 · 0.122 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.645 [0.630, 0.660] | 0.823 [0.812, 0.835] | 0.731 [0.716, 0.745] | 0.680 · 0.807 | 0.625 · 0.822 | 0.682 · 0.899 | 0.671 · 0.787 | 0.630 · 0.862 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.691 [0.679, 0.704] | 0.845 [0.835, 0.854] | 0.747 [0.738, 0.757] | 0.648 · 0.826 | 0.635 · 0.859 | 0.769 · 0.896 | 0.665 · 0.796 | 0.717 · 0.852 |
| **six-head small ResNet, SGD, UPGrad** | 0.703 [0.691, 0.715] | 0.855 [0.848, 0.863] | 0.762 [0.751, 0.772] | 0.665 · 0.842 | 0.684 · 0.879 | 0.770 · 0.895 | 0.660 · 0.785 | 0.739 · 0.883 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.471 · 0.514 | 0.492 · 0.948 | 0.494 · 0.391 | 0.462 · 0.666 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.529 | 0.490 · 0.958 | 0.512 · 0.382 | 0.555 · 0.740 |
| **six-head small ResNet, SGD, UPGrad** | 0.485 · 0.537 | 0.496 · 0.962 | 0.513 · 0.424 | 0.532 · 0.707 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.544 [0.526, 0.562] | 0.604 [0.581, 0.631] | 0.613 [0.593, 0.633] | 0.594 · 0.717 | 0.525 · 0.524 | 0.524 · 0.803 | 0.568 · 0.553 | 0.600 · 0.568 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.599 [0.584, 0.613] | 0.655 [0.635, 0.678] | 0.632 [0.618, 0.645] | 0.571 · 0.738 | 0.579 · 0.610 | 0.690 · 0.807 | 0.514 · 0.540 | 0.614 · 0.540 |
| **six-head small ResNet, SGD, UPGrad** | 0.607 [0.593, 0.620] | 0.653 [0.634, 0.674] | 0.649 [0.633, 0.666] | 0.588 · 0.711 | 0.578 · 0.660 | 0.695 · 0.763 | 0.533 · 0.538 | 0.639 · 0.610 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.471 · 0.514 | 0.494 · 0.391 | 0.462 · 0.666 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.529 | 0.512 · 0.382 | 0.555 · 0.740 |
| **six-head small ResNet, SGD, UPGrad** | 0.485 · 0.537 | 0.513 · 0.424 | 0.532 · 0.707 |
