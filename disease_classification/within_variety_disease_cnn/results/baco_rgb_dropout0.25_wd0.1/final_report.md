# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.1`.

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
| **CNN, attention pool** | 0.491 ± 0.079 | 0.442 ± 0.046 | 0.458 · 0.592 | 0.486 · 0.570 | 0.514 · 0.541 | 0.503 · 0.382 | 0.522 · 0.468 |
| **CNN, mean pool** | 0.438 ± 0.052 | 0.403 ± 0.043 | 0.417 · 0.521 | 0.468 · 0.541 | 0.487 · 0.366 | 0.463 · 0.191 | 0.467 · 0.452 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.499 ± 0.021 | 0.569 ± 0.024 | 0.532 · 0.775 | 0.483 · 0.622 | 0.405 · 0.505 | 0.500 · 0.613 | 0.482 · 0.477 |
| **CNN, mean pool** | 0.527 ± 0.012 | 0.608 ± 0.012 | 0.607 · 0.783 | 0.500 · 0.628 | 0.415 · 0.497 | 0.540 · 0.633 | 0.492 · 0.484 |
