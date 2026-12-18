# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.539 ± 0.071 | 0.506 ± 0.031 | 0.547 · 0.630 | 0.497 · 0.520 | 0.541 · 0.500 | 0.497 · 0.200 | 0.469 · 0.444 |
| **CNN + CBAM, mean pool** | 0.579 ± 0.032 | 0.504 ± 0.028 | 0.517 · 0.606 | 0.494 · 0.505 | 0.511 · 0.522 | 0.480 · 0.250 | 0.508 · 0.451 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.501 ± 0.014 | 0.556 ± 0.015 | 0.514 · 0.725 | 0.497 · 0.591 | 0.426 · 0.521 | 0.524 · 0.608 | 0.491 · 0.524 |
| **CNN + CBAM, mean pool** | 0.496 ± 0.023 | 0.536 ± 0.017 | 0.485 · 0.653 | 0.499 · 0.605 | 0.460 · 0.532 | 0.504 · 0.623 | 0.501 · 0.491 |
