# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.1`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN, attention pool** | 0.412 [0.372, 0.450] | 0.356 [0.344, 0.385] | 0.374 · 0.471 | 0.500 · 0.556 | 0.500 · 0.329 | 0.425 · 0.195 | 0.532 · 0.486 |
| **CNN, mean pool** | 0.421 [0.384, 0.460] | 0.360 [0.341, 0.402] | 0.383 · 0.475 | 0.500 · 0.554 | 0.500 · 0.417 | 0.500 · 0.185 | 0.609 · 0.489 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.526 [0.478, 0.578] | 0.602 [0.555, 0.669] | 0.557 · 0.771 | 0.500 · 0.568 | 0.388 · 0.479 | 0.600 · 0.758 | 0.521 · 0.482 |
| **CNN, mean pool** | 0.509 [0.465, 0.558] | 0.592 [0.547, 0.661] | 0.561 · 0.775 | 0.500 · 0.603 | 0.388 · 0.488 | 0.600 · 0.747 | 0.447 · 0.428 |
