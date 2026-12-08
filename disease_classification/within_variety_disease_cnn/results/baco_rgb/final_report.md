# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.410 [0.373, 0.451] | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN, attention pool** | 0.428 [0.388, 0.466] | 0.378 [0.359, 0.417] | 0.424 [0.387, 0.462] | 0.429 · 0.476 | 0.500 · 0.560 | 0.500 · 0.325 | 0.388 · 0.168 | 0.403 · 0.339 |
| **CNN, mean pool** | 0.464 [0.417, 0.511] | 0.430 [0.402, 0.481] | 0.459 [0.413, 0.508] | 0.421 · 0.502 | 0.381 · 0.542 | 0.500 · 0.358 | 0.388 · 0.153 | 0.500 · 0.514 |

Fold k tests on row Rk of Baco; the next row (R1 after R5) is validation and the other 3 train.

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.522 [0.458, 0.590] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.536 [0.486, 0.590] | 0.609 [0.562, 0.675] | 0.561 [0.507, 0.620] | 0.589 · 0.773 | 0.469 · 0.617 | 0.434 · 0.494 | 0.580 · 0.756 | 0.521 · 0.486 |
| **CNN, mean pool** | 0.526 [0.482, 0.574] | 0.590 [0.544, 0.656] | 0.529 [0.478, 0.586] | 0.573 · 0.777 | 0.500 · 0.468 | 0.395 · 0.477 | 0.580 · 0.710 | 0.526 · 0.468 |

Fold k tests on row Rk of Baco; the next row (R1 after R5) is validation and the other 3 train.
