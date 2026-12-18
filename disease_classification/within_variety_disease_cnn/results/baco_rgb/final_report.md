# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb`.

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
| **CNN, attention pool** | 0.470 ± 0.040 | 0.425 ± 0.055 | 0.477 · 0.619 | 0.482 · 0.562 | 0.500 · 0.434 | 0.478 · 0.291 | 0.514 · 0.436 |
| **CNN, mean pool** | 0.489 ± 0.063 | 0.442 ± 0.046 | 0.500 · 0.607 | 0.438 · 0.551 | 0.476 · 0.432 | 0.433 · 0.170 | 0.506 · 0.479 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.533 ± 0.023 | 0.596 ± 0.019 | 0.553 · 0.789 | 0.505 · 0.593 | 0.410 · 0.504 | 0.548 · 0.662 | 0.546 · 0.508 |
| **CNN, mean pool** | 0.521 ± 0.014 | 0.581 ± 0.028 | 0.562 · 0.743 | 0.506 · 0.549 | 0.431 · 0.491 | 0.544 · 0.566 | 0.481 · 0.471 |
