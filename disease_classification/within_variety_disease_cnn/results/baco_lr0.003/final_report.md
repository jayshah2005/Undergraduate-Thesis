# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003`.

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
| **CNN, attention pool** | 0.531 ± 0.036 | 0.482 ± 0.007 | 0.508 · 0.602 | 0.561 · 0.617 | 0.530 · 0.471 | 0.490 · 0.281 | 0.495 · 0.479 |
| **CNN, mean pool** | 0.516 ± 0.034 | 0.487 ± 0.032 | 0.531 · 0.662 | 0.516 · 0.562 | 0.521 · 0.488 | 0.430 · 0.229 | 0.486 · 0.517 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.508 ± 0.031 | 0.566 ± 0.022 | 0.508 · 0.720 | 0.482 · 0.612 | 0.485 · 0.554 | 0.532 · 0.579 | 0.485 · 0.489 |
| **CNN, mean pool** | 0.517 ± 0.020 | 0.569 ± 0.032 | 0.537 · 0.738 | 0.500 · 0.603 | 0.500 · 0.555 | 0.540 · 0.630 | 0.462 · 0.460 |
