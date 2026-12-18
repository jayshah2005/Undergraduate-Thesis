# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.0001`.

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
| **CNN, attention pool** | 0.451 ± 0.055 | 0.389 ± 0.040 | 0.476 · 0.570 | 0.500 · 0.572 | 0.500 · 0.381 | 0.478 · 0.226 | 0.523 · 0.445 |
| **CNN, mean pool** | 0.431 ± 0.029 | 0.378 ± 0.040 | 0.465 · 0.549 | 0.500 · 0.565 | 0.500 · 0.375 | 0.480 · 0.317 | 0.520 · 0.443 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.519 ± 0.019 | 0.588 ± 0.012 | 0.582 · 0.784 | 0.507 · 0.594 | 0.408 · 0.488 | 0.524 · 0.617 | 0.502 · 0.474 |
| **CNN, mean pool** | 0.524 ± 0.025 | 0.591 ± 0.032 | 0.540 · 0.782 | 0.518 · 0.594 | 0.409 · 0.487 | 0.608 · 0.720 | 0.471 · 0.457 |
