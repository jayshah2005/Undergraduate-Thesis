# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN, attention pool** | 0.550 [0.525, 0.577] | 0.576 [0.543, 0.616] | 0.481 · 0.561 | 0.526 · 0.732 | 0.471 · 0.620 | 0.487 · 0.172 | 0.532 · 0.531 |
| **CNN, mean pool** | 0.586 [0.566, 0.606] | 0.600 [0.568, 0.636] | 0.522 · 0.691 | 0.500 · 0.740 | 0.500 · 0.653 | 0.500 · 0.163 | 0.561 · 0.560 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.585 [0.527, 0.640] | 0.481 [0.408, 0.561] | 0.601 · 0.675 | 0.542 · 0.554 | 0.804 · 0.826 | 0.462 · 0.392 | 0.575 · 0.250 |
| **CNN, mean pool** | 0.547 [0.489, 0.602] | 0.463 [0.393, 0.544] | 0.473 · 0.674 | 0.525 · 0.545 | 0.698 · 0.634 | 0.510 · 0.397 | 0.537 · 0.231 |
