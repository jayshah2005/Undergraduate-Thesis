# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN, attention pool** | 0.535 ± 0.040 | 0.490 ± 0.012 | 0.519 · 0.648 | 0.524 · 0.600 | 0.527 · 0.530 | 0.490 · 0.248 | 0.478 · 0.501 |
| **CNN, mean pool** | 0.538 ± 0.026 | 0.499 ± 0.017 | 0.511 · 0.634 | 0.506 · 0.554 | 0.500 · 0.474 | 0.475 · 0.237 | 0.500 · 0.530 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.514 ± 0.019 | 0.571 ± 0.026 | 0.542 · 0.698 | 0.479 · 0.608 | 0.476 · 0.524 | 0.540 · 0.605 | 0.469 · 0.488 |
| **CNN, mean pool** | 0.519 ± 0.024 | 0.568 ± 0.038 | 0.540 · 0.735 | 0.479 · 0.592 | 0.509 · 0.564 | 0.560 · 0.650 | 0.466 · 0.465 |
