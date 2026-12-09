# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003`.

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
| **CNN, attention pool** | 0.555 [0.525, 0.586] | 0.489 [0.458, 0.539] | 0.524 · 0.734 | 0.431 · 0.502 | 0.482 · 0.465 | 0.487 · 0.180 | 0.500 · 0.503 |
| **CNN, mean pool** | 0.520 [0.487, 0.550] | 0.454 [0.435, 0.497] | 0.479 · 0.707 | 0.500 · 0.510 | 0.500 · 0.560 | 0.512 · 0.295 | 0.500 · 0.441 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.503 [0.454, 0.555] | 0.550 [0.515, 0.603] | 0.587 · 0.698 | 0.435 · 0.591 | 0.456 · 0.526 | 0.500 · 0.677 | 0.534 · 0.519 |
| **CNN, mean pool** | 0.525 [0.473, 0.580] | 0.559 [0.515, 0.624] | 0.609 · 0.701 | 0.390 · 0.626 | 0.488 · 0.519 | 0.540 · 0.667 | 0.546 · 0.497 |
