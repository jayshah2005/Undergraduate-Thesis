# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.1`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.626 [0.606, 0.645] | 0.678 [0.662, 0.695] | 0.822 [0.810, 0.834] | 0.550 · 0.712 | 0.735 · 0.789 | 0.635 · 0.615 | 0.700 · 0.807 | 0.510 · 0.616 |
| **six-head CNN, SGD, MGDA** | 0.821 [0.802, 0.838] | 0.821 [0.802, 0.843] | 0.908 [0.897, 0.918] | 0.615 · 0.613 | 0.845 · 0.920 | 0.970 · 0.992 | 0.835 · 0.864 | 0.840 · 0.924 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.550 [0.538, 0.562] | 0.454 [0.427, 0.491] | 0.580 [0.566, 0.593] | 0.557 · 0.647 | 0.541 · 0.547 | 0.500 · 0.373 | 0.500 · 0.286 | 0.500 · 0.292 |
| **six-head CNN, SGD, MGDA** | 0.641 [0.621, 0.662] | 0.494 [0.469, 0.523] | 0.663 [0.643, 0.684] | 0.615 · 0.552 | 0.672 · 0.625 | 0.558 · 0.519 | 0.500 · 0.221 | 0.682 · 0.397 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.555 · 0.554 | 0.538 · 0.549 | 0.480 · 0.154 |
| **six-head CNN, SGD, MGDA** | 0.574 · 0.461 | 0.539 · 0.567 | 0.493 · 0.111 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.551 [0.539, 0.563] | 0.395 [0.367, 0.432] | 0.603 [0.590, 0.615] | 0.650 · 0.638 | 0.474 · 0.457 | 0.500 · 0.282 | 0.500 · 0.194 | 0.500 · 0.223 |
| **six-head CNN, SGD, MGDA** | 0.683 [0.662, 0.702] | 0.466 [0.438, 0.496] | 0.727 [0.709, 0.744] | 0.691 · 0.537 | 0.749 · 0.602 | 0.573 · 0.513 | 0.500 · 0.212 | 0.749 · 0.389 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.555 · 0.554 | 0.283 · 0.005 | 0.538 · 0.549 | 0.480 · 0.154 |
| **six-head CNN, SGD, MGDA** | 0.574 · 0.461 | 0.482 · 0.005 | 0.539 · 0.567 | 0.493 · 0.111 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.594 [0.579, 0.609] | 0.776 [0.762, 0.792] | 0.672 [0.654, 0.691] | 0.590 · 0.819 | 0.634 · 0.716 | 0.652 · 0.803 | 0.500 · 0.781 | 0.610 · 0.796 |
| **six-head CNN, SGD, MGDA** | 0.696 [0.682, 0.710] | 0.838 [0.829, 0.848] | 0.754 [0.741, 0.767] | 0.619 · 0.884 | 0.685 · 0.863 | 0.784 · 0.908 | 0.677 · 0.775 | 0.689 · 0.854 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.456 · 0.524 | 0.684 · 0.984 | 0.495 · 0.430 | 0.445 · 0.657 |
| **six-head CNN, SGD, MGDA** | 0.522 · 0.538 | 0.490 · 0.961 | 0.522 · 0.479 | 0.554 · 0.719 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.513 [0.498, 0.528] | 0.583 [0.564, 0.605] | 0.576 [0.554, 0.598] | 0.482 · 0.640 | 0.595 · 0.597 | 0.500 · 0.556 | 0.500 · 0.573 | 0.538 · 0.570 |
| **six-head CNN, SGD, MGDA** | 0.613 [0.597, 0.629] | 0.651 [0.632, 0.674] | 0.656 [0.637, 0.674] | 0.593 · 0.796 | 0.522 · 0.628 | 0.710 · 0.797 | 0.560 · 0.560 | 0.641 · 0.594 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.456 · 0.524 | 0.495 · 0.430 | 0.445 · 0.657 |
| **six-head CNN, SGD, MGDA** | 0.522 · 0.538 | 0.522 · 0.479 | 0.554 · 0.719 |
