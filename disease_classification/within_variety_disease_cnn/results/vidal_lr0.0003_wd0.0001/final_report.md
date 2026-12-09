# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN, attention pool** | 0.347 [0.299, 0.404] | 0.091 [0.078, 0.155] | 0.374 · 0.132 | 0.322 · 0.126 | 0.574 · 0.114 | 0.488 · 0.221 | 0.500 · 0.081 |
| **CNN, mean pool** | 0.457 [0.396, 0.520] | 0.107 [0.091, 0.160] | 0.613 · 0.176 | 0.413 · 0.142 | 0.681 · 0.123 | 0.500 · 0.345 | 0.500 · 0.161 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.484 [0.440, 0.526] | 0.709 [0.679, 0.753] | 0.658 · 0.883 | 0.512 · 0.713 | 0.481 · 0.863 | 0.484 · 0.641 | 0.484 · 0.720 |
| **CNN, mean pool** | 0.492 [0.444, 0.536] | 0.711 [0.678, 0.758] | 0.627 · 0.876 | 0.512 · 0.706 | 0.469 · 0.840 | 0.484 · 0.656 | 0.544 · 0.766 |
