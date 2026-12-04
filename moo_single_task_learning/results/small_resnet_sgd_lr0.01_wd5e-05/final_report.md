# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.01_wd5e-05`.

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
| **six-head small ResNet, SGD, SVD-PGA** | 0.840 [0.824, 0.855] | 0.913 [0.903, 0.923] | 0.956 [0.949, 0.962] | 0.555 · 0.608 | 0.950 · 0.993 | 1.000 · 1.000 | 0.860 · 0.958 | 0.835 · 0.939 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.851 [0.837, 0.866] | 0.918 [0.907, 0.928] | 0.959 [0.953, 0.965] | 0.625 · 0.608 | 0.955 · 0.998 | 0.985 · 0.991 | 0.820 · 0.912 | 0.870 · 0.987 |
| **six-head small ResNet, SGD, UPGrad** | 0.900 [0.888, 0.912] | 0.957 [0.950, 0.964] | 0.979 [0.975, 0.983] | 0.605 · 0.690 | 0.990 · 1.000 | 0.990 · 0.998 | 0.965 · 0.992 | 0.950 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.611 [0.601, 0.620] | 0.418 [0.401, 0.443] | 0.637 [0.624, 0.649] | 0.684 · 0.556 | 0.707 · 0.621 | 0.500 · 0.507 | 0.529 · 0.219 | 0.677 · 0.468 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.634 [0.614, 0.655] | 0.460 [0.445, 0.485] | 0.675 [0.657, 0.691] | 0.674 · 0.578 | 0.699 · 0.666 | 0.551 · 0.479 | 0.530 · 0.247 | 0.703 · 0.430 |
| **six-head small ResNet, SGD, UPGrad** | 0.641 [0.622, 0.659] | 0.501 [0.480, 0.527] | 0.692 [0.678, 0.706] | 0.672 · 0.579 | 0.709 · 0.600 | 0.535 · 0.484 | 0.515 · 0.243 | 0.697 · 0.413 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.385 | 0.419 · 0.496 | 0.500 · 0.143 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.503 | 0.468 · 0.479 | 0.498 · 0.125 |
| **six-head small ResNet, SGD, UPGrad** | 0.542 · 0.465 | 0.445 · 0.549 | 0.489 · 0.087 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.683 [0.673, 0.692] | 0.407 [0.390, 0.432] | 0.732 [0.721, 0.743] | 0.772 · 0.545 | 0.791 · 0.612 | 0.500 · 0.503 | 0.625 · 0.203 | 0.759 · 0.466 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.710 [0.690, 0.730] | 0.454 [0.438, 0.478] | 0.768 [0.756, 0.780] | 0.738 · 0.570 | 0.787 · 0.664 | 0.613 · 0.471 | 0.615 · 0.245 | 0.780 · 0.428 |
| **six-head small ResNet, SGD, UPGrad** | 0.661 [0.645, 0.678] | 0.343 [0.333, 0.358] | 0.684 [0.671, 0.698] | 0.754 · 0.563 | 0.670 · 0.390 | 0.602 · 0.480 | 0.578 · 0.232 | 0.629 · 0.216 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.385 | 0.496 · 0.004 | 0.419 · 0.496 | 0.500 · 0.143 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.484 · 0.503 | 0.486 · 0.013 | 0.468 · 0.479 | 0.498 · 0.125 |
| **six-head small ResNet, SGD, UPGrad** | 0.542 · 0.465 | 0.325 · 0.005 | 0.445 · 0.549 | 0.489 · 0.087 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.691 [0.678, 0.704] | 0.855 [0.848, 0.862] | 0.762 [0.753, 0.772] | 0.666 · 0.835 | 0.684 · 0.859 | 0.734 · 0.904 | 0.662 · 0.790 | 0.716 · 0.885 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.695 [0.682, 0.708] | 0.853 [0.846, 0.860] | 0.756 [0.748, 0.765] | 0.656 · 0.858 | 0.677 · 0.867 | 0.772 · 0.902 | 0.652 · 0.796 | 0.728 · 0.880 |
| **six-head small ResNet, SGD, UPGrad** | 0.701 [0.688, 0.714] | 0.862 [0.857, 0.867] | 0.772 [0.764, 0.780] | 0.668 · 0.870 | 0.692 · 0.866 | 0.731 · 0.910 | 0.688 · 0.791 | 0.737 · 0.883 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.500 · 0.552 | 0.488 · 0.971 | 0.528 · 0.427 | 0.483 · 0.691 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.488 · 0.529 | 0.492 · 0.968 | 0.506 · 0.388 | 0.530 · 0.705 |
| **six-head small ResNet, SGD, UPGrad** | 0.508 · 0.562 | 0.498 · 0.966 | 0.508 · 0.445 | 0.508 · 0.711 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.595 [0.578, 0.612] | 0.650 [0.634, 0.672] | 0.655 [0.641, 0.669] | 0.610 · 0.726 | 0.578 · 0.620 | 0.614 · 0.731 | 0.555 · 0.554 | 0.626 · 0.631 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.595 [0.581, 0.610] | 0.647 [0.629, 0.669] | 0.645 [0.633, 0.657] | 0.576 · 0.722 | 0.571 · 0.642 | 0.691 · 0.809 | 0.488 · 0.512 | 0.671 · 0.617 |
| **six-head small ResNet, SGD, UPGrad** | 0.602 [0.586, 0.617] | 0.663 [0.645, 0.684] | 0.661 [0.649, 0.674] | 0.588 · 0.741 | 0.590 · 0.628 | 0.613 · 0.780 | 0.574 · 0.546 | 0.663 · 0.636 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.500 · 0.552 | 0.528 · 0.427 | 0.483 · 0.691 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.488 · 0.529 | 0.506 · 0.388 | 0.530 · 0.705 |
| **six-head small ResNet, SGD, UPGrad** | 0.508 · 0.562 | 0.508 · 0.445 | 0.508 · 0.711 |
