# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1`.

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
| **CNN, attention pool** | 0.527 ± 0.051 | 0.495 ± 0.046 | 0.525 · 0.659 | 0.537 · 0.626 | 0.495 · 0.511 | 0.463 · 0.236 | 0.519 · 0.497 |
| **CNN, mean pool** | 0.519 ± 0.058 | 0.457 ± 0.066 | 0.505 · 0.639 | 0.480 · 0.500 | 0.521 · 0.491 | 0.503 · 0.251 | 0.486 · 0.458 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.500 ± 0.025 | 0.551 ± 0.011 | 0.487 · 0.734 | 0.501 · 0.612 | 0.488 · 0.535 | 0.528 · 0.590 | 0.463 · 0.480 |
| **CNN, mean pool** | 0.506 ± 0.016 | 0.549 ± 0.015 | 0.536 · 0.710 | 0.511 · 0.614 | 0.490 · 0.571 | 0.496 · 0.607 | 0.492 · 0.493 |
