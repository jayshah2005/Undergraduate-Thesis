# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.0001_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + ECA, attention pool** | 0.531 ± 0.038 | 0.499 ± 0.043 | 0.511 · 0.612 | 0.508 · 0.552 | 0.515 · 0.488 | 0.478 · 0.238 | 0.509 · 0.497 |
| **CNN + ECA, mean pool** | 0.576 ± 0.016 | 0.510 ± 0.044 | 0.527 · 0.646 | 0.497 · 0.558 | 0.511 · 0.479 | 0.497 · 0.272 | 0.513 · 0.482 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.515 ± 0.024 | 0.551 ± 0.018 | 0.540 · 0.713 | 0.476 · 0.607 | 0.463 · 0.531 | 0.544 · 0.619 | 0.503 · 0.481 |
| **CNN + ECA, mean pool** | 0.517 ± 0.027 | 0.586 ± 0.031 | 0.492 · 0.747 | 0.474 · 0.590 | 0.482 · 0.565 | 0.540 · 0.658 | 0.498 · 0.479 |
