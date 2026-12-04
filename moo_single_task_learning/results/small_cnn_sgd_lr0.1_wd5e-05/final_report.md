# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.1_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.446 [0.431, 0.462] | 0.547 [0.535, 0.563] | 0.752 [0.741, 0.764] | 0.405 · 0.557 | 0.475 · 0.486 | 0.474 · 0.534 | 0.390 · 0.558 | 0.485 · 0.805 |
| **six-head CNN, SGD, MGDA** | 0.829 [0.811, 0.846] | 0.865 [0.847, 0.882] | 0.942 [0.933, 0.951] | 0.595 · 0.649 | 0.875 · 0.895 | 0.955 · 0.986 | 0.895 · 0.939 | 0.825 · 0.950 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.552 [0.546, 0.558] | 0.434 [0.413, 0.457] | 0.564 [0.553, 0.574] | 0.501 · 0.438 | 0.500 · 0.596 | 0.500 · 0.462 | 0.500 · 0.302 | 0.505 · 0.255 |
| **six-head CNN, SGD, MGDA** | 0.578 [0.562, 0.595] | 0.470 [0.451, 0.495] | 0.647 [0.633, 0.661] | 0.500 · 0.426 | 0.701 · 0.619 | 0.542 · 0.530 | 0.585 · 0.240 | 0.687 · 0.394 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.595 · 0.496 | 0.550 · 0.556 | 0.492 · 0.108 |
| **six-head CNN, SGD, MGDA** | 0.508 · 0.415 | 0.416 · 0.533 | 0.500 · 0.135 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.542 [0.534, 0.550] | 0.324 [0.302, 0.352] | 0.561 [0.547, 0.573] | 0.521 · 0.361 | 0.500 · 0.505 | 0.500 · 0.441 | 0.471 · 0.125 | 0.506 · 0.201 |
| **six-head CNN, SGD, MGDA** | 0.632 [0.616, 0.647] | 0.454 [0.433, 0.479] | 0.732 [0.720, 0.745] | 0.500 · 0.401 | 0.791 · 0.616 | 0.563 · 0.526 | 0.659 · 0.236 | 0.755 · 0.378 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.595 · 0.496 | 0.195 · 0.005 | 0.550 · 0.556 | 0.492 · 0.108 |
| **six-head CNN, SGD, MGDA** | 0.508 · 0.415 | 0.498 · 0.006 | 0.416 · 0.533 | 0.500 · 0.135 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.524 [0.512, 0.536] | 0.737 [0.724, 0.750] | 0.601 [0.588, 0.613] | 0.524 · 0.779 | 0.500 · 0.723 | 0.547 · 0.795 | 0.637 · 0.738 | 0.500 · 0.823 |
| **six-head CNN, SGD, MGDA** | 0.688 [0.675, 0.701] | 0.844 [0.835, 0.853] | 0.748 [0.736, 0.760] | 0.621 · 0.853 | 0.630 · 0.867 | 0.772 · 0.895 | 0.685 · 0.779 | 0.686 · 0.854 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.481 · 0.532 | 0.514 · 0.952 | 0.433 · 0.339 | 0.481 · 0.671 |
| **six-head CNN, SGD, MGDA** | 0.515 · 0.542 | 0.549 · 0.969 | 0.564 · 0.491 | 0.530 · 0.710 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.482 [0.469, 0.495] | 0.554 [0.536, 0.579] | 0.528 [0.515, 0.540] | 0.521 · 0.654 | 0.500 · 0.603 | 0.500 · 0.562 | 0.494 · 0.455 | 0.500 · 0.578 |
| **six-head CNN, SGD, MGDA** | 0.629 [0.613, 0.645] | 0.651 [0.631, 0.674] | 0.646 [0.630, 0.662] | 0.603 · 0.724 | 0.595 · 0.688 | 0.691 · 0.748 | 0.567 · 0.543 | 0.629 · 0.628 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.481 · 0.532 | 0.433 · 0.339 | 0.481 · 0.671 |
| **six-head CNN, SGD, MGDA** | 0.515 · 0.542 | 0.564 · 0.491 | 0.530 · 0.710 |
