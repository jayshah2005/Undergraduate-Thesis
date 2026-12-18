# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.536 ± 0.052 | 0.470 ± 0.029 | 0.498 · 0.656 | 0.491 · 0.539 | 0.521 · 0.468 | 0.490 · 0.203 | 0.509 · 0.429 |
| **CNN + ECA, mean pool** | 0.559 ± 0.039 | 0.502 ± 0.017 | 0.505 · 0.673 | 0.500 · 0.537 | 0.521 · 0.508 | 0.495 · 0.198 | 0.470 · 0.426 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.501 ± 0.023 | 0.549 ± 0.031 | 0.505 · 0.705 | 0.484 · 0.582 | 0.474 · 0.558 | 0.544 · 0.626 | 0.467 · 0.508 |
| **CNN + ECA, mean pool** | 0.518 ± 0.022 | 0.553 ± 0.038 | 0.524 · 0.660 | 0.507 · 0.588 | 0.495 · 0.559 | 0.532 · 0.615 | 0.500 · 0.470 |
