# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.1`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN, attention pool** | 0.455 ± 0.056 | 0.102 ± 0.015 | 0.481 · 0.253 | 0.466 · 0.127 | 0.548 · 0.166 | 0.523 · 0.241 | 0.500 · 0.088 |
| **CNN, mean pool** | 0.463 ± 0.034 | 0.094 ± 0.004 | 0.520 · 0.218 | 0.523 · 0.183 | 0.577 · 0.098 | 0.508 · 0.253 | 0.648 · 0.196 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.510 ± 0.029 | 0.715 ± 0.016 | 0.582 · 0.861 | 0.604 · 0.725 | 0.497 · 0.851 | 0.515 · 0.627 | 0.524 · 0.756 |
| **CNN, mean pool** | 0.525 ± 0.051 | 0.722 ± 0.027 | 0.585 · 0.853 | 0.601 · 0.732 | 0.543 · 0.860 | 0.476 · 0.602 | 0.527 · 0.760 |
