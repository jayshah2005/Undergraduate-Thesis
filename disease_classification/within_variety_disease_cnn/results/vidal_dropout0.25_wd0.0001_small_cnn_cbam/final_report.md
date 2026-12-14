# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.387 [0.332, 0.439] | 0.097 [0.081, 0.166] | 0.367 · 0.183 | 0.386 · 0.123 | 0.500 · 0.146 | 0.488 · 0.241 | 0.646 · 0.099 |
| **CNN + CBAM, mean pool** | 0.400 [0.349, 0.441] | 0.090 [0.085, 0.110] | 0.404 · 0.120 | 0.500 · 0.162 | 0.532 · 0.073 | 0.500 · 0.232 | 0.500 · 0.293 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.487 [0.449, 0.525] | 0.710 [0.684, 0.750] | 0.603 · 0.868 | 0.500 · 0.743 | 0.469 · 0.863 | 0.498 · 0.624 | 0.544 · 0.778 |
| **CNN + CBAM, mean pool** | 0.504 [0.458, 0.546] | 0.726 [0.694, 0.765] | 0.658 · 0.880 | 0.540 · 0.765 | 0.469 · 0.861 | 0.456 · 0.604 | 0.573 · 0.760 |
