# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1`.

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
| **CNN, attention pool** | 0.537 ± 0.057 | 0.488 ± 0.024 | 0.519 · 0.634 | 0.489 · 0.561 | 0.501 · 0.460 | 0.488 · 0.242 | 0.503 · 0.519 |
| **CNN, mean pool** | 0.512 ± 0.063 | 0.496 ± 0.044 | 0.509 · 0.657 | 0.501 · 0.539 | 0.506 · 0.472 | 0.497 · 0.286 | 0.492 · 0.527 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.506 ± 0.015 | 0.550 ± 0.036 | 0.559 · 0.732 | 0.493 · 0.601 | 0.487 · 0.541 | 0.500 · 0.578 | 0.457 · 0.460 |
| **CNN, mean pool** | 0.506 ± 0.023 | 0.533 ± 0.023 | 0.534 · 0.695 | 0.493 · 0.613 | 0.465 · 0.546 | 0.524 · 0.549 | 0.474 · 0.476 |
