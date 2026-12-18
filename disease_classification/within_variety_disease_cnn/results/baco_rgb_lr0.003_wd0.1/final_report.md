# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1`.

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
| **CNN, attention pool** | 0.517 ± 0.035 | 0.441 ± 0.020 | 0.429 · 0.515 | 0.488 · 0.525 | 0.474 · 0.388 | 0.475 · 0.299 | 0.503 · 0.465 |
| **CNN, mean pool** | 0.532 ± 0.039 | 0.469 ± 0.023 | 0.517 · 0.563 | 0.491 · 0.571 | 0.474 · 0.419 | 0.460 · 0.270 | 0.488 · 0.472 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.529 ± 0.026 | 0.578 ± 0.035 | 0.585 · 0.769 | 0.514 · 0.646 | 0.439 · 0.504 | 0.524 · 0.515 | 0.493 · 0.508 |
| **CNN, mean pool** | 0.520 ± 0.026 | 0.594 ± 0.026 | 0.539 · 0.779 | 0.500 · 0.573 | 0.443 · 0.499 | 0.520 · 0.630 | 0.490 · 0.456 |
