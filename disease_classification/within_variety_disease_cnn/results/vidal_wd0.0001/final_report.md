# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.0001`.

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
| **CNN, attention pool** | 0.437 [0.402, 0.481] | 0.087 [0.082, 0.105] | 0.478 · 0.158 | 0.500 · 0.137 | 0.638 · 0.081 | 0.500 · 0.307 | 0.604 · 0.064 |
| **CNN, mean pool** | 0.453 [0.382, 0.525] | 0.092 [0.084, 0.117] | 0.528 · 0.168 | 0.602 · 0.236 | 0.574 · 0.070 | 0.500 · 0.227 | 0.510 · 0.058 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.508 [0.458, 0.557] | 0.720 [0.682, 0.770] | 0.645 · 0.864 | 0.552 · 0.749 | 0.469 · 0.871 | 0.495 · 0.619 | 0.571 · 0.763 |
| **CNN, mean pool** | 0.504 [0.456, 0.554] | 0.716 [0.680, 0.764] | 0.638 · 0.879 | 0.552 · 0.720 | 0.481 · 0.862 | 0.467 · 0.641 | 0.529 · 0.766 |
