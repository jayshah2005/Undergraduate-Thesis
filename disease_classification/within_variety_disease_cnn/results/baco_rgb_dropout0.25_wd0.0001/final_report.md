# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN, attention pool** | 0.489 ± 0.075 | 0.435 ± 0.050 | 0.436 · 0.585 | 0.505 · 0.564 | 0.514 · 0.539 | 0.470 · 0.343 | 0.510 · 0.479 |
| **CNN, mean pool** | 0.428 ± 0.043 | 0.396 ± 0.046 | 0.410 · 0.537 | 0.499 · 0.562 | 0.508 · 0.365 | 0.443 · 0.193 | 0.474 · 0.451 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.502 ± 0.011 | 0.557 ± 0.021 | 0.554 · 0.777 | 0.482 · 0.623 | 0.400 · 0.496 | 0.500 · 0.610 | 0.480 · 0.475 |
| **CNN, mean pool** | 0.527 ± 0.021 | 0.608 ± 0.032 | 0.573 · 0.788 | 0.503 · 0.634 | 0.403 · 0.500 | 0.572 · 0.691 | 0.493 · 0.495 |
