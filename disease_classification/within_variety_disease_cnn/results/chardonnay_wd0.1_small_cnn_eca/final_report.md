# Disease CNN: CNN + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.1_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN + ECA, attention pool** | 0.550 [0.525, 0.574] | 0.583 [0.555, 0.617] | 0.463 · 0.510 | 0.500 · 0.728 | 0.471 · 0.610 | 0.487 · 0.174 | 0.573 · 0.517 |
| **CNN + ECA, mean pool** | 0.567 [0.539, 0.595] | 0.579 [0.550, 0.614] | 0.481 · 0.610 | 0.500 · 0.711 | 0.471 · 0.606 | 0.500 · 0.171 | 0.546 · 0.471 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + ECA, attention pool** | 0.618 [0.567, 0.666] | 0.491 [0.422, 0.567] | 0.529 · 0.663 | 0.575 · 0.557 | 0.858 · 0.858 | 0.526 · 0.374 | 0.488 · 0.245 |
| **CNN + ECA, mean pool** | 0.536 [0.491, 0.582] | 0.470 [0.398, 0.547] | 0.529 · 0.674 | 0.583 · 0.572 | 0.705 · 0.796 | 0.510 · 0.407 | 0.512 · 0.252 |
