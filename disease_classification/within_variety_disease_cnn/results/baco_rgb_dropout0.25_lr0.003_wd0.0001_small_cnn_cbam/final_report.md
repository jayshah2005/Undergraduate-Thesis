# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN + CBAM, attention pool** | 0.508 ± 0.078 | 0.458 ± 0.040 | 0.465 · 0.553 | 0.493 · 0.569 | 0.479 · 0.452 | 0.478 · 0.281 | 0.497 · 0.475 |
| **CNN + CBAM, mean pool** | 0.498 ± 0.079 | 0.451 ± 0.063 | 0.435 · 0.555 | 0.459 · 0.569 | 0.484 · 0.521 | 0.480 · 0.219 | 0.495 · 0.433 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.513 ± 0.016 | 0.567 ± 0.032 | 0.594 · 0.737 | 0.516 · 0.636 | 0.436 · 0.529 | 0.528 · 0.607 | 0.453 · 0.436 |
| **CNN + CBAM, mean pool** | 0.520 ± 0.033 | 0.592 ± 0.040 | 0.581 · 0.791 | 0.500 · 0.622 | 0.451 · 0.548 | 0.516 · 0.536 | 0.437 · 0.438 |
