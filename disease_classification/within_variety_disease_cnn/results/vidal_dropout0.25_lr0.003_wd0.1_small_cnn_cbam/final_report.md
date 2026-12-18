# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.414 ± 0.048 | 0.094 ± 0.013 | 0.411 · 0.189 | 0.459 · 0.124 | 0.433 · 0.111 | 0.489 · 0.180 | 0.473 · 0.197 |
| **CNN + CBAM, mean pool** | 0.440 ± 0.056 | 0.103 ± 0.018 | 0.469 · 0.186 | 0.464 · 0.166 | 0.511 · 0.125 | 0.504 · 0.247 | 0.512 · 0.102 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.508 ± 0.008 | 0.728 ± 0.030 | 0.588 · 0.843 | 0.507 · 0.752 | 0.512 · 0.856 | 0.495 · 0.616 | 0.526 · 0.761 |
| **CNN + CBAM, mean pool** | 0.510 ± 0.031 | 0.709 ± 0.021 | 0.618 · 0.877 | 0.549 · 0.712 | 0.528 · 0.849 | 0.512 · 0.611 | 0.513 · 0.764 |
