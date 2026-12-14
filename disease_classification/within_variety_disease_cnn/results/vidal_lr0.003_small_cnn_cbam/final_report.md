# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.435 [0.381, 0.505] | 0.089 [0.084, 0.112] | 0.527 · 0.233 | 0.492 · 0.130 | 0.500 · 0.091 | 0.500 · 0.242 | 0.656 · 0.088 |
| **CNN + CBAM, mean pool** | 0.419 [0.353, 0.488] | 0.083 [0.080, 0.104] | 0.517 · 0.129 | 0.481 · 0.132 | 0.500 · 0.150 | 0.500 · 0.183 | 0.417 · 0.047 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.495 [0.445, 0.541] | 0.731 [0.697, 0.772] | 0.603 · 0.869 | 0.512 · 0.779 | 0.518 · 0.869 | 0.456 · 0.616 | 0.523 · 0.752 |
| **CNN + CBAM, mean pool** | 0.519 [0.469, 0.567] | 0.733 [0.702, 0.769] | 0.579 · 0.880 | 0.556 · 0.807 | 0.553 · 0.865 | 0.439 · 0.596 | 0.555 · 0.738 |
