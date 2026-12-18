# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.0001`.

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
| **CNN, attention pool** | 0.505 ± 0.043 | 0.437 ± 0.028 | 0.421 · 0.515 | 0.478 · 0.530 | 0.490 · 0.395 | 0.488 · 0.291 | 0.500 · 0.481 |
| **CNN, mean pool** | 0.530 ± 0.051 | 0.460 ± 0.031 | 0.515 · 0.575 | 0.476 · 0.535 | 0.490 · 0.439 | 0.473 · 0.279 | 0.500 · 0.478 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.516 ± 0.008 | 0.571 ± 0.020 | 0.600 · 0.784 | 0.504 · 0.649 | 0.414 · 0.504 | 0.516 · 0.517 | 0.462 · 0.469 |
| **CNN, mean pool** | 0.507 ± 0.009 | 0.585 ± 0.019 | 0.550 · 0.754 | 0.493 · 0.572 | 0.420 · 0.506 | 0.532 · 0.670 | 0.459 · 0.438 |
