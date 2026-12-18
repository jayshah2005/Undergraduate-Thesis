# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.1`.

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
| **CNN, attention pool** | 0.472 ± 0.079 | 0.415 ± 0.063 | 0.492 · 0.618 | 0.496 · 0.549 | 0.500 · 0.437 | 0.490 · 0.314 | 0.537 · 0.468 |
| **CNN, mean pool** | 0.479 ± 0.061 | 0.426 ± 0.038 | 0.500 · 0.604 | 0.443 · 0.553 | 0.464 · 0.420 | 0.440 · 0.201 | 0.485 · 0.468 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.523 ± 0.020 | 0.581 ± 0.020 | 0.526 · 0.792 | 0.494 · 0.590 | 0.432 · 0.519 | 0.528 · 0.606 | 0.522 · 0.506 |
| **CNN, mean pool** | 0.530 ± 0.017 | 0.579 ± 0.038 | 0.553 · 0.717 | 0.499 · 0.545 | 0.428 · 0.490 | 0.552 · 0.572 | 0.505 · 0.473 |
