# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN, attention pool** | 0.530 [0.492, 0.568] | 0.491 [0.461, 0.539] | 0.500 · 0.692 | 0.529 · 0.682 | 0.500 · 0.454 | 0.387 · 0.207 | 0.500 · 0.568 |
| **CNN, mean pool** | 0.511 [0.479, 0.544] | 0.467 [0.443, 0.514] | 0.500 · 0.693 | 0.535 · 0.569 | 0.500 · 0.406 | 0.562 · 0.261 | 0.500 · 0.474 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.497 [0.456, 0.536] | 0.532 [0.498, 0.588] | 0.465 · 0.609 | 0.416 · 0.576 | 0.467 · 0.490 | 0.500 · 0.668 | 0.473 · 0.436 |
| **CNN, mean pool** | 0.506 [0.462, 0.552] | 0.534 [0.493, 0.591] | 0.653 · 0.630 | 0.500 · 0.584 | 0.392 · 0.523 | 0.500 · 0.656 | 0.442 · 0.501 |
