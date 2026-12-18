# Disease CNN: CNN + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN + CBAM, attention pool** | 0.532 ± 0.023 | 0.543 ± 0.033 | 0.501 · 0.576 | 0.498 · 0.688 | 0.501 · 0.679 | 0.443 · 0.179 | 0.500 · 0.474 |
| **CNN + CBAM, mean pool** | 0.547 ± 0.032 | 0.549 ± 0.018 | 0.495 · 0.600 | 0.480 · 0.655 | 0.493 · 0.649 | 0.465 · 0.159 | 0.517 · 0.511 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + CBAM, attention pool** | 0.590 ± 0.029 | 0.469 ± 0.038 | 0.504 · 0.631 | 0.542 · 0.542 | 0.697 · 0.722 | 0.515 · 0.445 | 0.557 · 0.273 |
| **CNN + CBAM, mean pool** | 0.596 ± 0.030 | 0.493 ± 0.023 | 0.527 · 0.621 | 0.545 · 0.549 | 0.768 · 0.765 | 0.513 · 0.416 | 0.542 · 0.256 |
