# Disease CNN: CNN + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.541 ± 0.022 | 0.536 ± 0.025 | 0.472 · 0.529 | 0.535 · 0.709 | 0.528 · 0.718 | 0.513 · 0.271 | 0.515 · 0.505 |
| **CNN + ECA, mean pool** | 0.513 ± 0.014 | 0.525 ± 0.024 | 0.449 · 0.524 | 0.506 · 0.692 | 0.483 · 0.649 | 0.522 · 0.263 | 0.534 · 0.493 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + ECA, attention pool** | 0.574 ± 0.028 | 0.484 ± 0.013 | 0.523 · 0.679 | 0.528 · 0.522 | 0.718 · 0.702 | 0.525 · 0.543 | 0.497 · 0.270 |
| **CNN + ECA, mean pool** | 0.589 ± 0.026 | 0.480 ± 0.017 | 0.537 · 0.690 | 0.530 · 0.513 | 0.742 · 0.719 | 0.528 · 0.555 | 0.525 · 0.279 |
