# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + CBAM, attention pool** | 0.473 [0.421, 0.527] | 0.092 [0.088, 0.108] | 0.528 · 0.154 | 0.500 · 0.327 | 0.521 · 0.079 | 0.488 · 0.241 | 0.802 · 0.167 |
| **CNN + CBAM, mean pool** | 0.478 [0.396, 0.560] | 0.095 [0.089, 0.116] | 0.427 · 0.126 | 0.534 · 0.167 | 0.500 · 0.100 | 0.562 · 0.407 | 0.552 · 0.065 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.482 [0.430, 0.532] | 0.702 [0.668, 0.746] | 0.564 · 0.849 | 0.540 · 0.742 | 0.469 · 0.858 | 0.503 · 0.573 | 0.587 · 0.762 |
| **CNN + CBAM, mean pool** | 0.507 [0.465, 0.547] | 0.720 [0.686, 0.766] | 0.656 · 0.882 | 0.549 · 0.741 | 0.469 · 0.854 | 0.521 · 0.598 | 0.485 · 0.730 |
