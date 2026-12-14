# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.428 [0.347, 0.510] | 0.078 [0.073, 0.095] | 0.435 · 0.112 | 0.405 · 0.101 | 0.387 · 0.074 | 0.500 · 0.177 | 0.625 · 0.187 |
| **CNN + CBAM, mean pool** | 0.440 [0.371, 0.519] | 0.094 [0.085, 0.129] | 0.434 · 0.149 | 0.508 · 0.197 | 0.532 · 0.104 | 0.500 · 0.249 | 0.542 · 0.059 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.527 [0.471, 0.578] | 0.725 [0.690, 0.774] | 0.616 · 0.864 | 0.512 · 0.727 | 0.572 · 0.858 | 0.519 · 0.567 | 0.539 · 0.782 |
| **CNN + CBAM, mean pool** | 0.500 [0.459, 0.539] | 0.736 [0.702, 0.772] | 0.632 · 0.889 | 0.500 · 0.816 | 0.542 · 0.858 | 0.512 · 0.592 | 0.529 · 0.774 |
