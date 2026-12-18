# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.1`.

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
| **CNN, attention pool** | 0.545 ± 0.030 | 0.487 ± 0.021 | 0.510 · 0.621 | 0.521 · 0.644 | 0.505 · 0.506 | 0.497 · 0.235 | 0.490 · 0.446 |
| **CNN, mean pool** | 0.532 ± 0.030 | 0.491 ± 0.035 | 0.554 · 0.653 | 0.489 · 0.560 | 0.509 · 0.551 | 0.458 · 0.268 | 0.501 · 0.542 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.502 ± 0.008 | 0.540 ± 0.022 | 0.480 · 0.678 | 0.461 · 0.598 | 0.474 · 0.518 | 0.512 · 0.586 | 0.472 · 0.476 |
| **CNN, mean pool** | 0.498 ± 0.034 | 0.547 ± 0.023 | 0.508 · 0.696 | 0.492 · 0.598 | 0.458 · 0.531 | 0.504 · 0.600 | 0.502 · 0.510 |
