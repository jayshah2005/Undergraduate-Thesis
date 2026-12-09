# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.003`.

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
| **CNN, attention pool** | 0.385 [0.351, 0.431] | 0.087 [0.078, 0.126] | 0.453 · 0.123 | 0.424 · 0.097 | 0.553 · 0.119 | 0.488 · 0.177 | 0.562 · 0.183 |
| **CNN, mean pool** | 0.398 [0.333, 0.471] | 0.088 [0.080, 0.117] | 0.503 · 0.172 | 0.386 · 0.097 | 0.500 · 0.101 | 0.500 · 0.218 | 0.573 · 0.202 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.501 [0.450, 0.548] | 0.710 [0.671, 0.763] | 0.586 · 0.861 | 0.512 · 0.736 | 0.511 · 0.866 | 0.519 · 0.614 | 0.514 · 0.781 |
| **CNN, mean pool** | 0.513 [0.460, 0.563] | 0.722 [0.686, 0.773] | 0.656 · 0.880 | 0.540 · 0.735 | 0.530 · 0.844 | 0.450 · 0.638 | 0.541 · 0.782 |
