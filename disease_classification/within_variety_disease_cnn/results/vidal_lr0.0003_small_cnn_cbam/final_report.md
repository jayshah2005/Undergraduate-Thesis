# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + CBAM, attention pool** | 0.452 ± 0.046 | 0.100 ± 0.012 | 0.497 · 0.247 | 0.464 · 0.170 | 0.511 · 0.135 | 0.488 · 0.212 | 0.475 · 0.186 |
| **CNN + CBAM, mean pool** | 0.466 ± 0.066 | 0.114 ± 0.016 | 0.543 · 0.213 | 0.461 · 0.173 | 0.535 · 0.122 | 0.506 · 0.296 | 0.537 · 0.197 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.499 ± 0.043 | 0.709 ± 0.009 | 0.604 · 0.871 | 0.550 · 0.708 | 0.530 · 0.857 | 0.476 · 0.590 | 0.510 · 0.712 |
| **CNN + CBAM, mean pool** | 0.531 ± 0.033 | 0.730 ± 0.023 | 0.601 · 0.857 | 0.541 · 0.749 | 0.559 · 0.869 | 0.511 · 0.644 | 0.543 · 0.751 |
