# Disease CNN: CNN + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN + CBAM, attention pool** | 0.496 ± 0.034 | 0.481 ± 0.022 | 0.430 · 0.484 | 0.490 · 0.668 | 0.495 · 0.624 | 0.503 · 0.257 | 0.501 · 0.490 |
| **CNN + CBAM, mean pool** | 0.528 ± 0.029 | 0.514 ± 0.045 | 0.489 · 0.485 | 0.497 · 0.661 | 0.480 · 0.666 | 0.497 · 0.246 | 0.507 · 0.499 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + CBAM, attention pool** | 0.591 ± 0.027 | 0.481 ± 0.018 | 0.528 · 0.692 | 0.520 · 0.511 | 0.639 · 0.758 | 0.550 · 0.486 | 0.523 · 0.265 |
| **CNN + CBAM, mean pool** | 0.580 ± 0.024 | 0.476 ± 0.026 | 0.537 · 0.682 | 0.515 · 0.514 | 0.690 · 0.632 | 0.545 · 0.514 | 0.530 · 0.276 |
