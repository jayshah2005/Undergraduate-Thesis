# Disease CNN: CNN + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN + CBAM, attention pool** | 0.580 [0.552, 0.608] | 0.531 [0.505, 0.578] | 0.500 · 0.453 | 0.500 · 0.597 | 0.486 · 0.640 | 0.500 · 0.137 | 0.589 · 0.544 |
| **CNN + CBAM, mean pool** | 0.553 [0.525, 0.581] | 0.562 [0.526, 0.608] | 0.500 · 0.560 | 0.484 · 0.705 | 0.471 · 0.599 | 0.500 · 0.148 | 0.530 · 0.480 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + CBAM, attention pool** | 0.523 [0.468, 0.577] | 0.526 [0.454, 0.607] | 0.516 · 0.698 | 0.533 · 0.533 | 0.506 · 0.827 | 0.526 · 0.450 | 0.600 · 0.278 |
| **CNN + CBAM, mean pool** | 0.589 [0.535, 0.642] | 0.459 [0.393, 0.545] | 0.494 · 0.635 | 0.542 · 0.518 | 0.769 · 0.735 | 0.494 · 0.395 | 0.575 · 0.275 |
