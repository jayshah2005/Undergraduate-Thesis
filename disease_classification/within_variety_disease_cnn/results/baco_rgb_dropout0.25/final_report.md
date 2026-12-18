# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25`.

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
| **CNN, attention pool** | 0.491 ± 0.087 | 0.427 ± 0.046 | 0.455 · 0.581 | 0.486 · 0.565 | 0.514 · 0.543 | 0.465 · 0.344 | 0.520 · 0.465 |
| **CNN, mean pool** | 0.438 ± 0.047 | 0.400 ± 0.040 | 0.404 · 0.536 | 0.490 · 0.552 | 0.501 · 0.366 | 0.448 · 0.188 | 0.472 · 0.460 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.506 ± 0.024 | 0.565 ± 0.029 | 0.545 · 0.778 | 0.479 · 0.622 | 0.399 · 0.499 | 0.520 · 0.621 | 0.492 · 0.463 |
| **CNN, mean pool** | 0.531 ± 0.021 | 0.605 ± 0.028 | 0.581 · 0.788 | 0.500 · 0.628 | 0.429 · 0.499 | 0.572 · 0.691 | 0.484 · 0.465 |
