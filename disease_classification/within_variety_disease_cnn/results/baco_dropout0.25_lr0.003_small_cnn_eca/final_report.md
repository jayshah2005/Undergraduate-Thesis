# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.535 ± 0.047 | 0.496 ± 0.024 | 0.512 · 0.624 | 0.494 · 0.583 | 0.496 · 0.449 | 0.480 · 0.255 | 0.499 · 0.507 |
| **CNN + ECA, mean pool** | 0.563 ± 0.032 | 0.515 ± 0.025 | 0.507 · 0.608 | 0.500 · 0.563 | 0.505 · 0.393 | 0.480 · 0.234 | 0.500 · 0.504 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.500 ± 0.013 | 0.554 ± 0.015 | 0.513 · 0.730 | 0.442 · 0.607 | 0.460 · 0.532 | 0.528 · 0.640 | 0.493 · 0.493 |
| **CNN + ECA, mean pool** | 0.518 ± 0.037 | 0.587 ± 0.034 | 0.547 · 0.745 | 0.471 · 0.623 | 0.481 · 0.540 | 0.540 · 0.653 | 0.459 · 0.468 |
