# Disease CNN: CNN + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.545 ± 0.023 | 0.549 ± 0.026 | 0.465 · 0.546 | 0.515 · 0.715 | 0.560 · 0.718 | 0.505 · 0.262 | 0.520 · 0.513 |
| **CNN + ECA, mean pool** | 0.539 ± 0.018 | 0.527 ± 0.018 | 0.467 · 0.500 | 0.522 · 0.688 | 0.489 · 0.663 | 0.520 · 0.218 | 0.525 · 0.524 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + ECA, attention pool** | 0.591 ± 0.016 | 0.490 ± 0.010 | 0.552 · 0.689 | 0.535 · 0.516 | 0.725 · 0.767 | 0.541 · 0.545 | 0.565 · 0.274 |
| **CNN + ECA, mean pool** | 0.584 ± 0.026 | 0.474 ± 0.016 | 0.563 · 0.676 | 0.525 · 0.525 | 0.713 · 0.655 | 0.547 · 0.531 | 0.545 · 0.266 |
