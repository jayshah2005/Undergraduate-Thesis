# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1`.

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
| **CNN, attention pool** | 0.555 [0.530, 0.581] | 0.482 [0.449, 0.530] | 0.500 · 0.663 | 0.490 · 0.560 | 0.500 · 0.391 | 0.550 · 0.288 | 0.500 · 0.547 |
| **CNN, mean pool** | 0.551 [0.518, 0.586] | 0.523 [0.479, 0.582] | 0.500 · 0.672 | 0.511 · 0.577 | 0.500 · 0.494 | 0.450 · 0.184 | 0.500 · 0.537 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.486 [0.438, 0.533] | 0.545 [0.508, 0.599] | 0.649 · 0.770 | 0.385 · 0.613 | 0.404 · 0.503 | 0.500 · 0.624 | 0.474 · 0.469 |
| **CNN, mean pool** | 0.499 [0.465, 0.535] | 0.530 [0.500, 0.582] | 0.458 · 0.705 | 0.500 · 0.560 | 0.479 · 0.518 | 0.500 · 0.677 | 0.498 · 0.466 |
