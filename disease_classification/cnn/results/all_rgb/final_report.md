# Disease CNN: CNN, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (RGB)* | 0.573 [0.546, 0.599] | 0.427 [0.401, 0.464] | 0.622 [0.595, 0.647] | 0.545 · 0.447 | 0.599 · 0.598 | 0.630 · 0.612 | 0.567 · 0.297 | 0.583 · 0.410 |
| **CNN, attention pool** | 0.615 [0.590, 0.638] | 0.408 [0.385, 0.441] | 0.614 [0.589, 0.639] | 0.618 · 0.464 | 0.646 · 0.625 | 0.631 · 0.536 | 0.532 · 0.321 | 0.647 · 0.437 |
| **CNN, mean pool** | 0.607 [0.581, 0.631] | 0.411 [0.387, 0.445] | 0.619 [0.594, 0.643] | 0.582 · 0.457 | 0.650 · 0.595 | 0.624 · 0.506 | 0.532 · 0.393 | 0.648 · 0.426 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.458 · 0.412 | 0.445 · 0.468 | 0.497 · 0.117 |
| **CNN, attention pool** | 0.483 · 0.393 | 0.445 · 0.435 | 0.501 · 0.139 |
| **CNN, mean pool** | 0.443 · 0.398 | 0.450 · 0.435 | 0.512 · 0.162 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.683 [0.660, 0.706] | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN, attention pool** | 0.669 [0.650, 0.688] | 0.838 [0.827, 0.849] | 0.747 [0.732, 0.762] | 0.632 · 0.873 | 0.672 · 0.852 | 0.709 · 0.906 | 0.635 · 0.759 | 0.700 · 0.850 |
| **CNN, mean pool** | 0.671 [0.652, 0.689] | 0.832 [0.823, 0.842] | 0.742 [0.728, 0.757] | 0.642 · 0.874 | 0.657 · 0.848 | 0.711 · 0.885 | 0.640 · 0.760 | 0.706 · 0.842 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN, attention pool** | 0.492 · 0.533 | 0.502 · 0.949 | 0.528 · 0.503 | 0.498 · 0.755 |
| **CNN, mean pool** | 0.492 · 0.521 | 0.563 · 0.943 | 0.525 · 0.486 | 0.498 · 0.722 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (RGB)* | 0.585 [0.559, 0.611] | 0.637 [0.607, 0.670] | 0.615 [0.587, 0.642] | 0.582 · 0.736 | 0.615 · 0.656 | 0.654 · 0.738 | 0.527 · 0.549 | 0.592 · 0.542 |
| **CNN, attention pool** | 0.593 [0.571, 0.615] | 0.667 [0.644, 0.693] | 0.655 [0.635, 0.675] | 0.584 · 0.747 | 0.621 · 0.712 | 0.599 · 0.789 | 0.526 · 0.549 | 0.636 · 0.633 |
| **CNN, mean pool** | 0.583 [0.561, 0.605] | 0.648 [0.628, 0.672] | 0.643 [0.622, 0.663] | 0.595 · 0.756 | 0.576 · 0.677 | 0.577 · 0.715 | 0.533 · 0.538 | 0.636 · 0.631 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN, attention pool** | 0.492 · 0.533 | 0.528 · 0.503 | 0.498 · 0.755 |
| **CNN, mean pool** | 0.492 · 0.521 | 0.525 · 0.486 | 0.498 · 0.722 |
