# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.535 ± 0.060 | 0.481 ± 0.044 | 0.511 · 0.648 | 0.491 · 0.565 | 0.520 · 0.520 | 0.503 · 0.230 | 0.480 · 0.461 |
| **CNN + ECA, mean pool** | 0.578 ± 0.023 | 0.503 ± 0.044 | 0.505 · 0.680 | 0.500 · 0.516 | 0.523 · 0.563 | 0.488 · 0.261 | 0.521 · 0.455 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.495 ± 0.029 | 0.539 ± 0.022 | 0.486 · 0.683 | 0.531 · 0.606 | 0.488 · 0.565 | 0.484 · 0.587 | 0.467 · 0.483 |
| **CNN + ECA, mean pool** | 0.525 ± 0.015 | 0.576 ± 0.004 | 0.532 · 0.721 | 0.500 · 0.622 | 0.493 · 0.532 | 0.508 · 0.636 | 0.509 · 0.522 |
