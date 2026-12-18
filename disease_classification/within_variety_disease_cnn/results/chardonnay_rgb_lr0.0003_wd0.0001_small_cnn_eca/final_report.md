# Disease CNN: CNN + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_wd0.0001_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN + ECA, attention pool** | 0.542 ± 0.019 | 0.533 ± 0.016 | 0.481 · 0.516 | 0.535 · 0.710 | 0.532 · 0.713 | 0.497 · 0.266 | 0.508 · 0.512 |
| **CNN + ECA, mean pool** | 0.517 ± 0.009 | 0.525 ± 0.020 | 0.446 · 0.513 | 0.508 · 0.695 | 0.483 · 0.649 | 0.530 · 0.253 | 0.534 · 0.494 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + ECA, attention pool** | 0.574 ± 0.026 | 0.483 ± 0.013 | 0.519 · 0.675 | 0.525 · 0.523 | 0.708 · 0.700 | 0.530 · 0.542 | 0.515 · 0.274 |
| **CNN + ECA, mean pool** | 0.585 ± 0.024 | 0.478 ± 0.015 | 0.537 · 0.690 | 0.532 · 0.515 | 0.735 · 0.714 | 0.515 · 0.547 | 0.528 · 0.276 |
