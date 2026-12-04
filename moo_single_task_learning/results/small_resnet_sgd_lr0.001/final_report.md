# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.001`.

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
| **six-head small ResNet, SGD, SVD-PGA** | 0.874 [0.859, 0.888] | 0.927 [0.917, 0.938] | 0.969 [0.964, 0.974] | 0.580 · 0.628 | 0.960 · 0.996 | 0.985 · 0.996 | 0.875 · 0.939 | 0.970 · 0.997 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.887 [0.874, 0.899] | 0.940 [0.931, 0.949] | 0.974 [0.970, 0.978] | 0.575 · 0.626 | 0.955 · 0.995 | 0.985 · 0.990 | 0.950 · 0.985 | 0.970 · 0.998 |
| **six-head small ResNet, SGD, UPGrad** | 0.888 [0.877, 0.899] | 0.961 [0.957, 0.965] | 0.982 [0.980, 0.984] | 0.495 · 0.584 | 0.985 · 0.999 | 0.980 · 0.998 | 0.980 · 0.997 | 1.000 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.594 [0.572, 0.615] | 0.388 [0.368, 0.420] | 0.592 [0.572, 0.614] | 0.487 · 0.351 | 0.684 · 0.605 | 0.576 · 0.482 | 0.500 · 0.185 | 0.693 · 0.484 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.579 [0.557, 0.601] | 0.381 [0.363, 0.410] | 0.585 [0.565, 0.606] | 0.446 · 0.348 | 0.678 · 0.608 | 0.549 · 0.465 | 0.537 · 0.190 | 0.693 · 0.468 |
| **six-head small ResNet, SGD, UPGrad** | 0.619 [0.605, 0.632] | 0.478 [0.457, 0.506] | 0.660 [0.645, 0.673] | 0.684 · 0.590 | 0.701 · 0.614 | 0.438 · 0.351 | 0.562 · 0.249 | 0.721 · 0.459 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.470 · 0.384 | 0.478 · 0.448 | 0.515 · 0.125 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.442 · 0.380 | 0.474 · 0.429 | 0.504 · 0.121 |
| **six-head small ResNet, SGD, UPGrad** | 0.507 · 0.523 | 0.454 · 0.507 | 0.473 · 0.092 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.659 [0.639, 0.679] | 0.365 [0.347, 0.399] | 0.680 [0.665, 0.697] | 0.537 · 0.292 | 0.771 · 0.593 | 0.595 · 0.412 | 0.588 · 0.179 | 0.773 · 0.480 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.645 [0.625, 0.665] | 0.358 [0.341, 0.389] | 0.676 [0.661, 0.692] | 0.478 · 0.286 | 0.767 · 0.596 | 0.581 · 0.410 | 0.630 · 0.186 | 0.773 · 0.464 |
| **six-head small ResNet, SGD, UPGrad** | 0.699 [0.687, 0.711] | 0.461 [0.440, 0.490] | 0.732 [0.721, 0.743] | 0.765 · 0.578 | 0.791 · 0.603 | 0.504 · 0.332 | 0.648 · 0.239 | 0.799 · 0.454 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.470 · 0.384 | 0.426 · 0.013 | 0.478 · 0.448 | 0.515 · 0.125 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.442 · 0.380 | 0.420 · 0.012 | 0.474 · 0.429 | 0.504 · 0.121 |
| **six-head small ResNet, SGD, UPGrad** | 0.507 · 0.523 | 0.494 · 0.005 | 0.454 · 0.507 | 0.473 · 0.092 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.679 [0.664, 0.694] | 0.846 [0.838, 0.855] | 0.755 [0.744, 0.766] | 0.652 · 0.859 | 0.684 · 0.858 | 0.739 · 0.899 | 0.665 · 0.786 | 0.678 · 0.870 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.656 [0.641, 0.671] | 0.831 [0.821, 0.841] | 0.733 [0.722, 0.744] | 0.639 · 0.856 | 0.687 · 0.846 | 0.778 · 0.907 | 0.662 · 0.792 | 0.565 · 0.825 |
| **six-head small ResNet, SGD, UPGrad** | 0.699 [0.686, 0.710] | 0.842 [0.835, 0.850] | 0.750 [0.742, 0.758] | 0.679 · 0.872 | 0.721 · 0.842 | 0.674 · 0.882 | 0.681 · 0.785 | 0.745 · 0.876 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.484 · 0.557 | 0.539 · 0.965 | 0.522 · 0.452 | 0.501 · 0.695 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.491 · 0.538 | 0.541 · 0.963 | 0.476 · 0.360 | 0.509 · 0.707 |
| **six-head small ResNet, SGD, UPGrad** | 0.537 · 0.598 | 0.500 · 0.949 | 0.511 · 0.382 | 0.477 · 0.701 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.596 [0.577, 0.614] | 0.649 [0.629, 0.674] | 0.651 [0.636, 0.667] | 0.575 · 0.732 | 0.578 · 0.625 | 0.689 · 0.764 | 0.555 · 0.552 | 0.610 · 0.647 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.581 [0.564, 0.598] | 0.637 [0.619, 0.662] | 0.626 [0.613, 0.641] | 0.577 · 0.732 | 0.578 · 0.632 | 0.725 · 0.785 | 0.555 · 0.591 | 0.544 · 0.573 |
| **six-head small ResNet, SGD, UPGrad** | 0.589 [0.573, 0.603] | 0.644 [0.624, 0.667] | 0.633 [0.621, 0.645] | 0.591 · 0.746 | 0.650 · 0.677 | 0.505 · 0.696 | 0.567 · 0.542 | 0.645 · 0.604 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.484 · 0.557 | 0.522 · 0.452 | 0.501 · 0.695 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.491 · 0.538 | 0.476 · 0.360 | 0.509 · 0.707 |
| **six-head small ResNet, SGD, UPGrad** | 0.537 · 0.598 | 0.511 · 0.382 | 0.477 · 0.701 |
