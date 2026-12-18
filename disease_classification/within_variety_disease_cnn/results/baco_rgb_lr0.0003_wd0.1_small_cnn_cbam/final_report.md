# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.469 ± 0.044 | 0.431 ± 0.013 | 0.464 · 0.556 | 0.500 · 0.526 | 0.461 · 0.437 | 0.492 · 0.220 | 0.494 · 0.452 |
| **CNN + CBAM, mean pool** | 0.472 ± 0.064 | 0.425 ± 0.040 | 0.474 · 0.564 | 0.472 · 0.508 | 0.533 · 0.520 | 0.500 · 0.304 | 0.510 · 0.451 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.503 ± 0.008 | 0.569 ± 0.026 | 0.551 · 0.769 | 0.500 · 0.639 | 0.426 · 0.497 | 0.516 · 0.643 | 0.449 · 0.431 |
| **CNN + CBAM, mean pool** | 0.527 ± 0.022 | 0.593 ± 0.018 | 0.595 · 0.799 | 0.522 · 0.603 | 0.365 · 0.505 | 0.584 · 0.681 | 0.467 · 0.436 |
