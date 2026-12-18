# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003`.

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
| **CNN, attention pool** | 0.538 ± 0.073 | 0.491 ± 0.050 | 0.554 · 0.649 | 0.530 · 0.594 | 0.497 · 0.515 | 0.507 · 0.211 | 0.514 · 0.495 |
| **CNN, mean pool** | 0.532 ± 0.038 | 0.484 ± 0.055 | 0.500 · 0.641 | 0.489 · 0.546 | 0.524 · 0.511 | 0.497 · 0.220 | 0.509 · 0.502 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.491 ± 0.038 | 0.541 ± 0.033 | 0.489 · 0.719 | 0.501 · 0.612 | 0.483 · 0.533 | 0.528 · 0.589 | 0.444 · 0.480 |
| **CNN, mean pool** | 0.506 ± 0.023 | 0.546 ± 0.016 | 0.530 · 0.708 | 0.507 · 0.618 | 0.506 · 0.572 | 0.496 · 0.605 | 0.488 · 0.491 |
