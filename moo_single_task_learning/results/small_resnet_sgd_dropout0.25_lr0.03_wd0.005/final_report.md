# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005`.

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
| **six-head small ResNet, SGD, SVD-PGA** | 0.889 [0.872, 0.906] | 0.934 [0.920, 0.947] | 0.967 [0.959, 0.974] | 0.755 · 0.803 | 0.915 · 0.973 | 0.955 · 0.982 | 0.965 · 0.986 | 0.855 · 0.984 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.888 [0.871, 0.904] | 0.949 [0.938, 0.960] | 0.973 [0.966, 0.979] | 0.650 · 0.719 | 0.970 · 0.989 | 0.985 · 0.999 | 0.940 · 0.983 | 0.895 · 0.976 |
| **six-head small ResNet, SGD, UPGrad** | 0.851 [0.835, 0.867] | 0.924 [0.913, 0.935] | 0.967 [0.961, 0.972] | 0.640 · 0.764 | 0.950 · 0.980 | 0.985 · 0.998 | 0.900 · 0.953 | 0.780 · 0.987 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.606 [0.590, 0.621] | 0.482 [0.460, 0.512] | 0.675 [0.662, 0.689] | 0.604 · 0.531 | 0.695 · 0.570 | 0.495 · 0.502 | 0.511 · 0.185 | 0.687 · 0.494 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.659 [0.639, 0.681] | 0.479 [0.461, 0.504] | 0.675 [0.658, 0.693] | 0.623 · 0.539 | 0.713 · 0.610 | 0.576 · 0.454 | 0.565 · 0.252 | 0.688 · 0.393 |
| **six-head small ResNet, SGD, UPGrad** | 0.626 [0.613, 0.637] | 0.501 [0.478, 0.529] | 0.678 [0.665, 0.691] | 0.659 · 0.565 | 0.693 · 0.609 | 0.484 · 0.422 | 0.515 · 0.225 | 0.691 · 0.479 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.569 · 0.493 | 0.431 · 0.522 | 0.499 · 0.123 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.573 · 0.465 | 0.501 · 0.539 | 0.522 · 0.105 |
| **six-head small ResNet, SGD, UPGrad** | 0.494 · 0.489 | 0.546 · 0.564 | 0.504 · 0.104 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.601 [0.585, 0.617] | 0.409 [0.386, 0.439] | 0.676 [0.662, 0.689] | 0.662 · 0.511 | 0.625 · 0.529 | 0.496 · 0.497 | 0.530 · 0.156 | 0.656 · 0.326 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.683 [0.661, 0.704] | 0.421 [0.402, 0.447] | 0.707 [0.691, 0.722] | 0.607 · 0.467 | 0.776 · 0.596 | 0.632 · 0.451 | 0.598 · 0.228 | 0.687 · 0.369 |
| **six-head small ResNet, SGD, UPGrad** | 0.674 [0.661, 0.685] | 0.481 [0.455, 0.507] | 0.749 [0.737, 0.760] | 0.744 · 0.549 | 0.783 · 0.607 | 0.489 · 0.418 | 0.562 · 0.212 | 0.717 · 0.467 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.569 · 0.493 | 0.317 · 0.004 | 0.431 · 0.522 | 0.499 · 0.123 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.573 · 0.465 | 0.353 · 0.005 | 0.501 · 0.539 | 0.522 · 0.105 |
| **six-head small ResNet, SGD, UPGrad** | 0.494 · 0.489 | 0.456 · 0.005 | 0.546 · 0.564 | 0.504 · 0.104 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.682 [0.664, 0.699] | 0.844 [0.834, 0.853] | 0.736 [0.723, 0.748] | 0.626 · 0.863 | 0.666 · 0.845 | 0.753 · 0.895 | 0.675 · 0.812 | 0.683 · 0.850 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.671 [0.657, 0.684] | 0.844 [0.835, 0.852] | 0.741 [0.731, 0.750] | 0.622 · 0.858 | 0.659 · 0.824 | 0.723 · 0.882 | 0.652 · 0.810 | 0.703 · 0.856 |
| **six-head small ResNet, SGD, UPGrad** | 0.678 [0.662, 0.693] | 0.843 [0.834, 0.851] | 0.731 [0.717, 0.743] | 0.647 · 0.859 | 0.688 · 0.866 | 0.703 · 0.898 | 0.673 · 0.771 | 0.694 · 0.872 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.512 · 0.553 | 0.496 · 0.978 | 0.498 · 0.351 | 0.497 · 0.680 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.472 · 0.537 | 0.514 · 0.974 | 0.506 · 0.341 | 0.494 · 0.684 |
| **six-head small ResNet, SGD, UPGrad** | 0.475 · 0.520 | 0.549 · 0.974 | 0.521 · 0.417 | 0.477 · 0.657 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.601 [0.580, 0.621] | 0.624 [0.603, 0.648] | 0.617 [0.600, 0.635] | 0.567 · 0.704 | 0.604 · 0.594 | 0.660 · 0.747 | 0.568 · 0.572 | 0.598 · 0.596 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.559 [0.544, 0.574] | 0.633 [0.616, 0.655] | 0.632 [0.620, 0.644] | 0.517 · 0.679 | 0.585 · 0.619 | 0.601 · 0.743 | 0.500 · 0.568 | 0.611 · 0.641 |
| **six-head small ResNet, SGD, UPGrad** | 0.566 [0.547, 0.585] | 0.608 [0.591, 0.632] | 0.599 [0.581, 0.618] | 0.557 · 0.685 | 0.583 · 0.616 | 0.565 · 0.733 | 0.546 · 0.533 | 0.600 · 0.610 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.512 · 0.553 | 0.498 · 0.351 | 0.497 · 0.680 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.472 · 0.537 | 0.506 · 0.341 | 0.494 · 0.684 |
| **six-head small ResNet, SGD, UPGrad** | 0.475 · 0.520 | 0.521 · 0.417 | 0.477 · 0.657 |
