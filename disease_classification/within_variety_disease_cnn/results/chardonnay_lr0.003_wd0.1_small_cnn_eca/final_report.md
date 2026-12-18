# Disease CNN: CNN + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN + ECA, attention pool** | 0.555 ± 0.030 | 0.569 ± 0.026 | 0.506 · 0.619 | 0.486 · 0.654 | 0.477 · 0.660 | 0.495 · 0.229 | 0.533 · 0.535 |
| **CNN + ECA, mean pool** | 0.547 ± 0.036 | 0.564 ± 0.027 | 0.490 · 0.558 | 0.497 · 0.676 | 0.498 · 0.640 | 0.480 · 0.194 | 0.518 · 0.530 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + ECA, attention pool** | 0.579 ± 0.031 | 0.492 ± 0.041 | 0.550 · 0.653 | 0.557 · 0.543 | 0.767 · 0.832 | 0.510 · 0.442 | 0.537 · 0.249 |
| **CNN + ECA, mean pool** | 0.546 ± 0.069 | 0.465 ± 0.034 | 0.568 · 0.664 | 0.562 · 0.559 | 0.596 · 0.554 | 0.513 · 0.414 | 0.508 · 0.255 |
