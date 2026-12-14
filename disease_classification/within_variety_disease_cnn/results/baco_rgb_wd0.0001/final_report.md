# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.0001`.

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
| **CNN, attention pool** | 0.428 [0.385, 0.474] | 0.437 [0.402, 0.501] | 0.453 · 0.484 | 0.349 · 0.555 | 0.500 · 0.303 | 0.300 · 0.193 | 0.500 · 0.519 |
| **CNN, mean pool** | 0.469 [0.420, 0.516] | 0.427 [0.392, 0.482] | 0.432 · 0.489 | 0.374 · 0.555 | 0.500 · 0.339 | 0.375 · 0.151 | 0.500 · 0.476 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.544 [0.496, 0.596] | 0.606 [0.560, 0.670] | 0.589 · 0.773 | 0.492 · 0.582 | 0.434 · 0.498 | 0.500 · 0.752 | 0.595 · 0.512 |
| **CNN, mean pool** | 0.532 [0.485, 0.581] | 0.582 [0.536, 0.649] | 0.616 · 0.777 | 0.500 · 0.467 | 0.388 · 0.476 | 0.600 · 0.717 | 0.505 · 0.445 |
