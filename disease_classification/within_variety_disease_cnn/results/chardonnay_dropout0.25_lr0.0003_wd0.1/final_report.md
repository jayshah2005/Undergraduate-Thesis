# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_wd0.1`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN, attention pool** | 0.522 ± 0.025 | 0.541 ± 0.039 | 0.478 · 0.589 | 0.507 · 0.675 | 0.477 · 0.622 | 0.470 · 0.247 | 0.528 · 0.519 |
| **CNN, mean pool** | 0.527 ± 0.014 | 0.552 ± 0.014 | 0.489 · 0.579 | 0.499 · 0.676 | 0.486 · 0.657 | 0.450 · 0.197 | 0.516 · 0.505 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.549 ± 0.035 | 0.485 ± 0.026 | 0.536 · 0.676 | 0.585 · 0.544 | 0.600 · 0.613 | 0.519 · 0.406 | 0.542 · 0.236 |
| **CNN, mean pool** | 0.544 ± 0.046 | 0.460 ± 0.042 | 0.560 · 0.665 | 0.523 · 0.543 | 0.620 · 0.729 | 0.507 · 0.433 | 0.557 · 0.246 |
