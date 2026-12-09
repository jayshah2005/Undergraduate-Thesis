# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001`.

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
| **CNN, attention pool** | 0.535 [0.511, 0.558] | 0.564 [0.527, 0.622] | 0.500 · 0.582 | 0.500 · 0.761 | 0.456 · 0.670 | 0.463 · 0.181 | 0.504 · 0.536 |
| **CNN, mean pool** | 0.572 [0.544, 0.600] | 0.575 [0.541, 0.616] | 0.500 · 0.635 | 0.500 · 0.713 | 0.471 · 0.665 | 0.487 · 0.164 | 0.589 · 0.527 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.522 [0.473, 0.568] | 0.433 [0.370, 0.505] | 0.516 · 0.668 | 0.550 · 0.537 | 0.577 · 0.505 | 0.526 · 0.415 | 0.500 · 0.260 |
| **CNN, mean pool** | 0.604 [0.552, 0.654] | 0.502 [0.432, 0.583] | 0.511 · 0.689 | 0.567 · 0.569 | 0.817 · 0.822 | 0.510 · 0.364 | 0.525 · 0.249 |
