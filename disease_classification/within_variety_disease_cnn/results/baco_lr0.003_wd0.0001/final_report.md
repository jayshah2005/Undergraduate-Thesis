# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001`.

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
| **CNN, attention pool** | 0.523 ± 0.048 | 0.492 ± 0.014 | 0.499 · 0.587 | 0.542 · 0.631 | 0.519 · 0.436 | 0.480 · 0.275 | 0.486 · 0.508 |
| **CNN, mean pool** | 0.520 ± 0.043 | 0.511 ± 0.023 | 0.541 · 0.683 | 0.523 · 0.561 | 0.505 · 0.500 | 0.420 · 0.232 | 0.500 · 0.540 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.515 ± 0.028 | 0.555 ± 0.027 | 0.522 · 0.713 | 0.480 · 0.603 | 0.493 · 0.549 | 0.536 · 0.576 | 0.457 · 0.454 |
| **CNN, mean pool** | 0.501 ± 0.018 | 0.549 ± 0.016 | 0.541 · 0.736 | 0.497 · 0.607 | 0.482 · 0.530 | 0.536 · 0.649 | 0.461 · 0.455 |
