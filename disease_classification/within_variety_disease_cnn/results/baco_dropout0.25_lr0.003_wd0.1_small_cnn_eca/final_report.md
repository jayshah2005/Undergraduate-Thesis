# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.574 ± 0.018 | 0.517 ± 0.017 | 0.521 · 0.642 | 0.531 · 0.572 | 0.500 · 0.486 | 0.497 · 0.300 | 0.493 · 0.519 |
| **CNN + ECA, mean pool** | 0.574 ± 0.026 | 0.490 ± 0.029 | 0.530 · 0.621 | 0.512 · 0.555 | 0.496 · 0.504 | 0.537 · 0.286 | 0.509 · 0.470 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.504 ± 0.016 | 0.546 ± 0.020 | 0.521 · 0.708 | 0.450 · 0.601 | 0.480 · 0.527 | 0.560 · 0.657 | 0.454 · 0.462 |
| **CNN + ECA, mean pool** | 0.528 ± 0.029 | 0.581 ± 0.025 | 0.502 · 0.744 | 0.477 · 0.613 | 0.489 · 0.554 | 0.552 · 0.672 | 0.515 · 0.514 |
