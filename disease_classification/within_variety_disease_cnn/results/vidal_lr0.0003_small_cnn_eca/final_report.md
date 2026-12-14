# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + ECA, attention pool** | 0.434 [0.374, 0.494] | 0.098 [0.084, 0.133] | 0.532 · 0.237 | 0.375 · 0.105 | 0.440 · 0.105 | 0.500 · 0.258 | 0.677 · 0.108 |
| **CNN + ECA, mean pool** | 0.445 [0.385, 0.512] | 0.097 [0.085, 0.139] | 0.513 · 0.224 | 0.420 · 0.111 | 0.681 · 0.234 | 0.500 · 0.282 | 0.604 · 0.113 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.500 [0.456, 0.541] | 0.723 [0.691, 0.761] | 0.629 · 0.878 | 0.556 · 0.780 | 0.500 · 0.860 | 0.484 · 0.638 | 0.544 · 0.708 |
| **CNN + ECA, mean pool** | 0.525 [0.479, 0.570] | 0.721 [0.689, 0.767] | 0.614 · 0.873 | 0.512 · 0.731 | 0.542 · 0.854 | 0.567 · 0.656 | 0.544 · 0.695 |
