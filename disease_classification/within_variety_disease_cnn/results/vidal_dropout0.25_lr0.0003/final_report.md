# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003`.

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
| **CNN, attention pool** | 0.380 [0.301, 0.453] | 0.087 [0.077, 0.121] | 0.449 · 0.137 | 0.417 · 0.169 | 0.397 · 0.049 | 0.500 · 0.477 | 0.500 · 0.189 |
| **CNN, mean pool** | 0.444 [0.394, 0.479] | 0.106 [0.097, 0.136] | 0.556 · 0.191 | 0.432 · 0.119 | 0.638 · 0.165 | 0.500 · 0.303 | 0.500 · 0.094 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.482 [0.434, 0.528] | 0.719 [0.686, 0.767] | 0.599 · 0.878 | 0.481 · 0.720 | 0.500 · 0.857 | 0.450 · 0.634 | 0.557 · 0.766 |
| **CNN, mean pool** | 0.495 [0.455, 0.538] | 0.711 [0.682, 0.755] | 0.645 · 0.884 | 0.556 · 0.731 | 0.500 · 0.844 | 0.433 · 0.647 | 0.558 · 0.739 |
