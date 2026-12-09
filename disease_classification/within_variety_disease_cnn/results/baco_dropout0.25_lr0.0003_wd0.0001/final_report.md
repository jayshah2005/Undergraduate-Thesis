# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_wd0.0001`.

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
| **CNN, attention pool** | 0.580 [0.552, 0.610] | 0.489 [0.457, 0.539] | 0.524 · 0.686 | 0.524 · 0.595 | 0.550 · 0.544 | 0.487 · 0.178 | 0.500 · 0.505 |
| **CNN, mean pool** | 0.516 [0.483, 0.547] | 0.454 [0.434, 0.498] | 0.479 · 0.695 | 0.500 · 0.510 | 0.500 · 0.487 | 0.500 · 0.302 | 0.500 · 0.448 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.500 [0.451, 0.551] | 0.544 [0.507, 0.599] | 0.516 · 0.650 | 0.435 · 0.591 | 0.476 · 0.519 | 0.500 · 0.677 | 0.551 · 0.515 |
| **CNN, mean pool** | 0.491 [0.437, 0.545] | 0.543 [0.500, 0.605] | 0.615 · 0.672 | 0.390 · 0.626 | 0.397 · 0.500 | 0.540 · 0.668 | 0.484 · 0.514 |
