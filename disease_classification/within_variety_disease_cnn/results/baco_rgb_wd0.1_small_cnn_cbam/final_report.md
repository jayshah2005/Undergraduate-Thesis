# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.495 ± 0.071 | 0.439 ± 0.034 | 0.470 · 0.599 | 0.466 · 0.533 | 0.516 · 0.443 | 0.505 · 0.288 | 0.449 · 0.455 |
| **CNN + CBAM, mean pool** | 0.520 ± 0.062 | 0.472 ± 0.054 | 0.487 · 0.624 | 0.494 · 0.560 | 0.546 · 0.560 | 0.460 · 0.204 | 0.512 · 0.461 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.506 ± 0.010 | 0.583 ± 0.015 | 0.556 · 0.747 | 0.502 · 0.637 | 0.383 · 0.526 | 0.516 · 0.602 | 0.494 · 0.431 |
| **CNN + CBAM, mean pool** | 0.527 ± 0.017 | 0.603 ± 0.038 | 0.583 · 0.770 | 0.489 · 0.624 | 0.458 · 0.549 | 0.548 · 0.604 | 0.454 · 0.462 |
