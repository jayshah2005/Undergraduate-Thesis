# Disease CNN: CNN + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.0003_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.510 ± 0.036 | 0.497 ± 0.030 | 0.421 · 0.485 | 0.520 · 0.709 | 0.521 · 0.665 | 0.465 · 0.232 | 0.525 · 0.487 |
| **CNN + CBAM, mean pool** | 0.517 ± 0.029 | 0.509 ± 0.040 | 0.464 · 0.503 | 0.509 · 0.699 | 0.475 · 0.648 | 0.513 · 0.248 | 0.511 · 0.503 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + CBAM, attention pool** | 0.594 ± 0.026 | 0.487 ± 0.030 | 0.561 · 0.697 | 0.523 · 0.528 | 0.679 · 0.756 | 0.536 · 0.508 | 0.535 · 0.273 |
| **CNN + CBAM, mean pool** | 0.581 ± 0.039 | 0.477 ± 0.029 | 0.592 · 0.692 | 0.497 · 0.523 | 0.688 · 0.561 | 0.554 · 0.500 | 0.527 · 0.267 |
