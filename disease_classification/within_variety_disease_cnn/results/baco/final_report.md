# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco`.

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
| **CNN, attention pool** | 0.522 ± 0.043 | 0.484 ± 0.014 | 0.525 · 0.624 | 0.510 · 0.615 | 0.511 · 0.530 | 0.458 · 0.190 | 0.499 · 0.479 |
| **CNN, mean pool** | 0.523 ± 0.044 | 0.473 ± 0.034 | 0.540 · 0.656 | 0.495 · 0.567 | 0.529 · 0.490 | 0.472 · 0.315 | 0.500 · 0.526 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.502 ± 0.020 | 0.546 ± 0.020 | 0.498 · 0.676 | 0.457 · 0.599 | 0.481 · 0.514 | 0.520 · 0.592 | 0.453 · 0.461 |
| **CNN, mean pool** | 0.488 ± 0.017 | 0.537 ± 0.011 | 0.497 · 0.697 | 0.494 · 0.601 | 0.482 · 0.543 | 0.504 · 0.606 | 0.478 · 0.515 |
