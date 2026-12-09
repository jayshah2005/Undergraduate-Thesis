# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003`.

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
| **CNN, attention pool** | 0.542 [0.522, 0.566] | 0.564 [0.521, 0.619] | 0.522 · 0.566 | 0.500 · 0.728 | 0.471 · 0.613 | 0.463 · 0.180 | 0.528 · 0.562 |
| **CNN, mean pool** | 0.553 [0.525, 0.584] | 0.600 [0.556, 0.650] | 0.500 · 0.745 | 0.500 · 0.745 | 0.471 · 0.654 | 0.463 · 0.190 | 0.557 · 0.534 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.590 [0.539, 0.640] | 0.499 [0.433, 0.573] | 0.506 · 0.672 | 0.583 · 0.549 | 0.621 · 0.573 | 0.510 · 0.408 | 0.550 · 0.269 |
| **CNN, mean pool** | 0.613 [0.558, 0.666] | 0.522 [0.452, 0.598] | 0.494 · 0.677 | 0.608 · 0.559 | 0.804 · 0.842 | 0.526 · 0.381 | 0.550 · 0.245 |
