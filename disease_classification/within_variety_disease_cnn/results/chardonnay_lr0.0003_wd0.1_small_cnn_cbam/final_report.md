# Disease CNN: CNN + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.544 ± 0.021 | 0.570 ± 0.016 | 0.501 · 0.603 | 0.518 · 0.752 | 0.483 · 0.671 | 0.457 · 0.171 | 0.517 · 0.476 |
| **CNN + CBAM, mean pool** | 0.548 ± 0.013 | 0.559 ± 0.014 | 0.488 · 0.567 | 0.516 · 0.724 | 0.495 · 0.679 | 0.438 · 0.176 | 0.542 · 0.486 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + CBAM, attention pool** | 0.570 ± 0.040 | 0.486 ± 0.031 | 0.536 · 0.650 | 0.553 · 0.516 | 0.694 · 0.769 | 0.491 · 0.395 | 0.530 · 0.271 |
| **CNN + CBAM, mean pool** | 0.555 ± 0.061 | 0.480 ± 0.052 | 0.498 · 0.644 | 0.567 · 0.530 | 0.585 · 0.696 | 0.523 · 0.409 | 0.530 · 0.270 |
