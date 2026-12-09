# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN, attention pool** | 0.585 [0.556, 0.617] | 0.495 [0.466, 0.547] | 0.571 · 0.655 | 0.493 · 0.507 | 0.500 · 0.590 | 0.550 · 0.256 | 0.500 · 0.536 |
| **CNN, mean pool** | 0.560 [0.540, 0.578] | 0.473 [0.446, 0.522] | 0.554 · 0.664 | 0.475 · 0.551 | 0.500 · 0.338 | 0.500 · 0.268 | 0.500 · 0.505 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.496 [0.445, 0.548] | 0.546 [0.509, 0.607] | 0.582 · 0.732 | 0.425 · 0.618 | 0.434 · 0.525 | 0.560 · 0.680 | 0.399 · 0.439 |
| **CNN, mean pool** | 0.510 [0.460, 0.560] | 0.553 [0.512, 0.619] | 0.502 · 0.668 | 0.568 · 0.607 | 0.509 · 0.547 | 0.560 · 0.668 | 0.317 · 0.422 |
