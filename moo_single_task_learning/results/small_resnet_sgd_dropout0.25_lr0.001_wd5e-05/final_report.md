# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd5e-05`.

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
| **six-head small ResNet, SGD, SVD-PGA** | 0.869 [0.854, 0.883] | 0.920 [0.909, 0.931] | 0.965 [0.959, 0.970] | 0.590 · 0.619 | 0.930 · 0.992 | 0.975 · 0.988 | 0.915 · 0.957 | 0.935 · 0.995 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.873 [0.858, 0.886] | 0.927 [0.917, 0.936] | 0.970 [0.965, 0.974] | 0.565 · 0.617 | 0.975 · 0.996 | 0.975 · 0.993 | 0.915 · 0.954 | 0.935 · 0.996 |
| **six-head small ResNet, SGD, UPGrad** | 0.889 [0.876, 0.901] | 0.959 [0.955, 0.964] | 0.980 [0.978, 0.983] | 0.570 · 0.600 | 0.985 · 0.999 | 0.985 · 0.999 | 0.985 · 0.996 | 0.920 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.586 [0.564, 0.608] | 0.423 [0.400, 0.456] | 0.621 [0.601, 0.641] | 0.430 · 0.334 | 0.701 · 0.561 | 0.560 · 0.500 | 0.493 · 0.198 | 0.692 · 0.458 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.578 [0.556, 0.599] | 0.407 [0.383, 0.443] | 0.602 [0.581, 0.624] | 0.424 · 0.332 | 0.707 · 0.585 | 0.535 · 0.434 | 0.500 · 0.206 | 0.694 · 0.467 |
| **six-head small ResNet, SGD, UPGrad** | 0.634 [0.618, 0.650] | 0.483 [0.459, 0.514] | 0.675 [0.660, 0.688] | 0.674 · 0.563 | 0.691 · 0.529 | 0.586 · 0.503 | 0.546 · 0.207 | 0.685 · 0.483 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.447 · 0.427 | 0.501 · 0.481 | 0.508 · 0.120 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.451 · 0.412 | 0.478 · 0.461 | 0.497 · 0.115 |
| **six-head small ResNet, SGD, UPGrad** | 0.507 · 0.482 | 0.478 · 0.526 | 0.486 · 0.108 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.643 [0.622, 0.664] | 0.385 [0.363, 0.420] | 0.688 [0.671, 0.706] | 0.473 · 0.275 | 0.747 · 0.477 | 0.607 · 0.455 | 0.573 · 0.194 | 0.762 · 0.453 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.636 [0.615, 0.657] | 0.377 [0.353, 0.415] | 0.679 [0.661, 0.697] | 0.462 · 0.273 | 0.754 · 0.545 | 0.577 · 0.385 | 0.588 · 0.201 | 0.767 · 0.462 |
| **six-head small ResNet, SGD, UPGrad** | 0.685 [0.669, 0.702] | 0.435 [0.414, 0.469] | 0.730 [0.717, 0.743] | 0.758 · 0.550 | 0.718 · 0.511 | 0.601 · 0.436 | 0.636 · 0.202 | 0.714 · 0.371 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.447 · 0.427 | 0.408 · 0.010 | 0.501 · 0.481 | 0.508 · 0.120 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.451 · 0.412 | 0.400 · 0.010 | 0.478 · 0.461 | 0.497 · 0.115 |
| **six-head small ResNet, SGD, UPGrad** | 0.507 · 0.482 | 0.406 · 0.007 | 0.478 · 0.526 | 0.486 · 0.108 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.686 [0.669, 0.703] | 0.846 [0.836, 0.856] | 0.757 [0.745, 0.770] | 0.610 · 0.865 | 0.694 · 0.841 | 0.787 · 0.908 | 0.665 · 0.785 | 0.675 · 0.858 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.671 [0.654, 0.689] | 0.841 [0.832, 0.851] | 0.745 [0.733, 0.757] | 0.617 · 0.864 | 0.684 · 0.846 | 0.766 · 0.912 | 0.692 · 0.786 | 0.610 · 0.828 |
| **six-head small ResNet, SGD, UPGrad** | 0.650 [0.634, 0.666] | 0.848 [0.839, 0.857] | 0.744 [0.732, 0.755] | 0.610 · 0.869 | 0.696 · 0.881 | 0.734 · 0.907 | 0.681 · 0.790 | 0.550 · 0.842 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.482 · 0.545 | 0.595 · 0.962 | 0.531 · 0.450 | 0.532 · 0.716 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.466 · 0.541 | 0.485 · 0.965 | 0.516 · 0.379 | 0.545 · 0.725 |
| **six-head small ResNet, SGD, UPGrad** | 0.481 · 0.538 | 0.498 · 0.961 | 0.480 · 0.379 | 0.508 · 0.739 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.608 [0.587, 0.628] | 0.659 [0.638, 0.684] | 0.657 [0.640, 0.674] | 0.554 · 0.746 | 0.585 · 0.623 | 0.737 · 0.789 | 0.548 · 0.548 | 0.613 · 0.642 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.593 [0.572, 0.613] | 0.649 [0.629, 0.673] | 0.638 [0.622, 0.654] | 0.568 · 0.743 | 0.578 · 0.623 | 0.689 · 0.789 | 0.566 · 0.554 | 0.584 · 0.611 |
| **six-head small ResNet, SGD, UPGrad** | 0.560 [0.540, 0.579] | 0.637 [0.611, 0.665] | 0.616 [0.597, 0.635] | 0.542 · 0.721 | 0.596 · 0.667 | 0.634 · 0.766 | 0.575 · 0.577 | 0.479 · 0.523 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.482 · 0.545 | 0.531 · 0.450 | 0.532 · 0.716 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.466 · 0.541 | 0.516 · 0.379 | 0.545 · 0.725 |
| **six-head small ResNet, SGD, UPGrad** | 0.481 · 0.538 | 0.480 · 0.379 | 0.508 · 0.739 |
