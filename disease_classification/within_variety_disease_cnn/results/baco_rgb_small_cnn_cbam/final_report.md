# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.410 [0.373, 0.451] | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN + CBAM, attention pool** | 0.481 [0.439, 0.524] | 0.405 [0.381, 0.444] | 0.476 [0.430, 0.521] | 0.444 · 0.488 | 0.490 · 0.539 | 0.525 · 0.585 | 0.387 · 0.165 | 0.487 · 0.368 |
| **CNN + CBAM, mean pool** | 0.403 [0.366, 0.442] | 0.404 [0.376, 0.455] | 0.455 [0.411, 0.497] | 0.463 · 0.595 | 0.356 · 0.489 | 0.464 · 0.491 | 0.500 · 0.296 | 0.580 · 0.406 |

Fold k tests on row Rk of Baco; the next row (R1 after R5) is validation and the other 3 train.

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.522 [0.458, 0.590] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.496 [0.443, 0.547] | 0.572 [0.529, 0.636] | 0.507 [0.455, 0.561] | 0.616 · 0.782 | 0.529 · 0.637 | 0.346 · 0.487 | 0.500 · 0.579 | 0.397 · 0.418 |
| **CNN + CBAM, mean pool** | 0.521 [0.474, 0.567] | 0.585 [0.537, 0.657] | 0.513 [0.458, 0.572] | 0.585 · 0.780 | 0.495 · 0.633 | 0.392 · 0.503 | 0.560 · 0.521 | 0.468 · 0.447 |

Fold k tests on row Rk of Baco; the next row (R1 after R5) is validation and the other 3 train.
