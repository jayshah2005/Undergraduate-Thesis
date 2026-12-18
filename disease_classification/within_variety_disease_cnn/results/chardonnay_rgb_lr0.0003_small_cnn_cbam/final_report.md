# Disease CNN: CNN + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.505 ± 0.037 | 0.484 ± 0.031 | 0.493 · 0.511 | 0.531 · 0.717 | 0.478 · 0.630 | 0.470 · 0.215 | 0.521 · 0.499 |
| **CNN + CBAM, mean pool** | 0.505 ± 0.030 | 0.500 ± 0.033 | 0.433 · 0.508 | 0.524 · 0.688 | 0.504 · 0.673 | 0.503 · 0.244 | 0.500 · 0.480 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + CBAM, attention pool** | 0.586 ± 0.021 | 0.475 ± 0.017 | 0.556 · 0.676 | 0.490 · 0.539 | 0.691 · 0.673 | 0.537 · 0.511 | 0.550 · 0.286 |
| **CNN + CBAM, mean pool** | 0.590 ± 0.026 | 0.478 ± 0.018 | 0.547 · 0.688 | 0.500 · 0.505 | 0.673 · 0.660 | 0.546 · 0.504 | 0.568 · 0.265 |
