# Disease CNN: CNN + ECA, Baco + Chardonnay + Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/baco_chardonnay_vidal_small_cnn_eca`.

**What finished.**

- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.619 [0.619, 0.619] | 0.650 [0.650, 0.650] | 0.650 [0.650, 0.650] | 0.587 · 0.707 | 0.589 · 0.599 | 0.691 · 0.730 | 0.571 · 0.542 | 0.666 · 0.596 |
| *logistic regression (204 bands)* | 0.580 [0.557, 0.605] | 0.646 [0.618, 0.679] | 0.638 [0.614, 0.662] | 0.582 · 0.764 | 0.572 · 0.682 | 0.662 · 0.689 | 0.501 · 0.574 | 0.609 · 0.581 |
| **CNN + ECA, attention pool** | 0.625 [0.605, 0.643] | 0.639 [0.615, 0.666] | 0.647 [0.627, 0.668] | 0.591 · 0.769 | 0.587 · 0.657 | 0.654 · 0.747 | 0.612 · 0.602 | 0.635 · 0.608 |
| **CNN + ECA, mean pool** | 0.596 [0.574, 0.620] | 0.630 [0.610, 0.655] | 0.622 [0.602, 0.642] | 0.553 · 0.748 | 0.587 · 0.674 | 0.673 · 0.738 | 0.548 · 0.560 | 0.647 · 0.608 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.565 | 0.500 · 0.343 | 0.500 · 0.701 |
| *logistic regression* | 0.452 · 0.522 | 0.521 · 0.495 | 0.491 · 0.741 |
| **CNN + ECA, attention pool** | 0.515 · 0.520 | 0.545 · 0.491 | 0.564 · 0.722 |
| **CNN + ECA, mean pool** | 0.453 · 0.509 | 0.548 · 0.449 | 0.559 · 0.717 |
