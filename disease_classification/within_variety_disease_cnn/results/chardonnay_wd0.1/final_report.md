# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.1`.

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
| **CNN, attention pool** | 0.565 [0.537, 0.593] | 0.572 [0.542, 0.613] | 0.481 · 0.619 | 0.500 · 0.690 | 0.471 · 0.745 | 0.487 · 0.175 | 0.612 · 0.553 |
| **CNN, mean pool** | 0.553 [0.517, 0.585] | 0.581 [0.549, 0.620] | 0.500 · 0.602 | 0.500 · 0.731 | 0.486 · 0.612 | 0.412 · 0.177 | 0.589 · 0.558 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.536 [0.488, 0.583] | 0.440 [0.378, 0.512] | 0.516 · 0.668 | 0.575 · 0.548 | 0.615 · 0.700 | 0.526 · 0.392 | 0.462 · 0.268 |
| **CNN, mean pool** | 0.536 [0.478, 0.589] | 0.462 [0.394, 0.542] | 0.474 · 0.685 | 0.525 · 0.553 | 0.781 · 0.780 | 0.510 · 0.372 | 0.412 · 0.255 |
