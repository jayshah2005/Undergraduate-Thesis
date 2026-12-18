# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.1_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + CBAM, attention pool** | 0.556 ± 0.068 | 0.510 ± 0.033 | 0.516 · 0.631 | 0.494 · 0.570 | 0.500 · 0.417 | 0.500 · 0.224 | 0.528 · 0.551 |
| **CNN + CBAM, mean pool** | 0.570 ± 0.040 | 0.520 ± 0.030 | 0.524 · 0.631 | 0.507 · 0.564 | 0.492 · 0.481 | 0.495 · 0.205 | 0.494 · 0.511 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.517 ± 0.018 | 0.544 ± 0.017 | 0.540 · 0.698 | 0.490 · 0.587 | 0.467 · 0.538 | 0.520 · 0.612 | 0.513 · 0.501 |
| **CNN + CBAM, mean pool** | 0.521 ± 0.009 | 0.546 ± 0.020 | 0.511 · 0.700 | 0.505 · 0.614 | 0.490 · 0.551 | 0.516 · 0.604 | 0.509 · 0.478 |
