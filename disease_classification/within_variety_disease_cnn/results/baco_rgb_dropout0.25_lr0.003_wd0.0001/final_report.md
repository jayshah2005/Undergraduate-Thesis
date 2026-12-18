# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001`.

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
| **CNN, attention pool** | 0.520 ± 0.079 | 0.464 ± 0.057 | 0.464 · 0.610 | 0.489 · 0.583 | 0.506 · 0.474 | 0.448 · 0.221 | 0.528 · 0.483 |
| **CNN, mean pool** | 0.475 ± 0.073 | 0.444 ± 0.053 | 0.410 · 0.554 | 0.471 · 0.561 | 0.494 · 0.503 | 0.470 · 0.295 | 0.504 · 0.530 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.527 ± 0.020 | 0.576 ± 0.018 | 0.572 · 0.771 | 0.511 · 0.634 | 0.453 · 0.524 | 0.520 · 0.519 | 0.488 · 0.480 |
| **CNN, mean pool** | 0.521 ± 0.015 | 0.576 ± 0.027 | 0.596 · 0.791 | 0.485 · 0.603 | 0.422 · 0.501 | 0.552 · 0.676 | 0.496 · 0.450 |
