# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + CBAM, attention pool** | 0.552 ± 0.052 | 0.495 ± 0.039 | 0.523 · 0.642 | 0.508 · 0.585 | 0.498 · 0.473 | 0.517 · 0.237 | 0.495 · 0.412 |
| **CNN + CBAM, mean pool** | 0.541 ± 0.046 | 0.490 ± 0.014 | 0.512 · 0.602 | 0.506 · 0.575 | 0.500 · 0.448 | 0.497 · 0.218 | 0.500 · 0.502 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.501 ± 0.020 | 0.538 ± 0.014 | 0.526 · 0.696 | 0.489 · 0.610 | 0.480 · 0.562 | 0.508 · 0.622 | 0.475 · 0.472 |
| **CNN + CBAM, mean pool** | 0.510 ± 0.018 | 0.552 ± 0.027 | 0.490 · 0.724 | 0.539 · 0.610 | 0.476 · 0.549 | 0.508 · 0.593 | 0.481 · 0.513 |
