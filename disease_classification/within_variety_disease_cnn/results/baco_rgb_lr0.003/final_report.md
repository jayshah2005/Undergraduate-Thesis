# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003`.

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
| **CNN, attention pool** | 0.514 ± 0.033 | 0.437 ± 0.023 | 0.426 · 0.516 | 0.500 · 0.524 | 0.513 · 0.418 | 0.453 · 0.290 | 0.499 · 0.467 |
| **CNN, mean pool** | 0.523 ± 0.052 | 0.449 ± 0.044 | 0.481 · 0.562 | 0.500 · 0.556 | 0.491 · 0.457 | 0.463 · 0.312 | 0.507 · 0.481 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.521 ± 0.024 | 0.575 ± 0.033 | 0.584 · 0.776 | 0.503 · 0.645 | 0.424 · 0.506 | 0.516 · 0.517 | 0.489 · 0.499 |
| **CNN, mean pool** | 0.514 ± 0.015 | 0.598 ± 0.016 | 0.570 · 0.778 | 0.500 · 0.584 | 0.432 · 0.503 | 0.516 · 0.622 | 0.462 · 0.453 |
