# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001`.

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
| **CNN, attention pool** | 0.432 ± 0.033 | 0.090 ± 0.002 | 0.478 · 0.186 | 0.431 · 0.128 | 0.454 · 0.073 | 0.498 · 0.215 | 0.542 · 0.103 |
| **CNN, mean pool** | 0.455 ± 0.006 | 0.107 ± 0.014 | 0.513 · 0.235 | 0.489 · 0.128 | 0.675 · 0.146 | 0.500 · 0.313 | 0.500 · 0.105 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.503 ± 0.031 | 0.718 ± 0.028 | 0.562 · 0.852 | 0.561 · 0.749 | 0.490 · 0.859 | 0.486 · 0.593 | 0.549 · 0.761 |
| **CNN, mean pool** | 0.514 ± 0.028 | 0.719 ± 0.017 | 0.601 · 0.860 | 0.548 · 0.748 | 0.514 · 0.858 | 0.565 · 0.656 | 0.534 · 0.761 |
