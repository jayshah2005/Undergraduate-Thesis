# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1`.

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
| **CNN, attention pool** | 0.572 [0.544, 0.600] | 0.573 [0.534, 0.621] | 0.522 · 0.515 | 0.500 · 0.763 | 0.471 · 0.722 | 0.487 · 0.204 | 0.572 · 0.557 |
| **CNN, mean pool** | 0.564 [0.533, 0.596] | 0.571 [0.537, 0.612] | 0.503 · 0.635 | 0.500 · 0.655 | 0.471 · 0.692 | 0.463 · 0.166 | 0.609 · 0.564 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.612 [0.558, 0.664] | 0.527 [0.458, 0.603] | 0.471 · 0.679 | 0.600 · 0.533 | 0.790 · 0.844 | 0.526 · 0.407 | 0.650 · 0.270 |
| **CNN, mean pool** | 0.566 [0.512, 0.620] | 0.497 [0.428, 0.575] | 0.492 · 0.685 | 0.558 · 0.555 | 0.655 · 0.782 | 0.526 · 0.366 | 0.525 · 0.252 |
