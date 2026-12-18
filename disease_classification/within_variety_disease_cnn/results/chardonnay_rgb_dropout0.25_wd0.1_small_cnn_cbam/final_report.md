# Disease CNN: CNN + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.523 ± 0.041 | 0.506 ± 0.034 | 0.461 · 0.509 | 0.501 · 0.674 | 0.496 · 0.617 | 0.498 · 0.226 | 0.516 · 0.502 |
| **CNN + CBAM, mean pool** | 0.546 ± 0.022 | 0.524 ± 0.028 | 0.460 · 0.515 | 0.522 · 0.664 | 0.488 · 0.627 | 0.510 · 0.258 | 0.529 · 0.517 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + CBAM, attention pool** | 0.587 ± 0.035 | 0.476 ± 0.022 | 0.545 · 0.696 | 0.518 · 0.502 | 0.672 · 0.594 | 0.529 · 0.503 | 0.550 · 0.289 |
| **CNN + CBAM, mean pool** | 0.564 ± 0.048 | 0.462 ± 0.014 | 0.512 · 0.686 | 0.522 · 0.500 | 0.691 · 0.718 | 0.530 · 0.491 | 0.525 · 0.288 |
