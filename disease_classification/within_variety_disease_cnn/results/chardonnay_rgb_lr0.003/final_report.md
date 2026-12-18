# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN, attention pool** | 0.547 ± 0.020 | 0.547 ± 0.037 | 0.497 · 0.556 | 0.521 · 0.682 | 0.503 · 0.712 | 0.513 · 0.274 | 0.519 · 0.517 |
| **CNN, mean pool** | 0.541 ± 0.023 | 0.541 ± 0.043 | 0.497 · 0.546 | 0.524 · 0.692 | 0.503 · 0.654 | 0.500 · 0.223 | 0.515 · 0.523 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.589 ± 0.040 | 0.481 ± 0.023 | 0.569 · 0.689 | 0.540 · 0.530 | 0.722 · 0.745 | 0.546 · 0.539 | 0.540 · 0.266 |
| **CNN, mean pool** | 0.605 ± 0.018 | 0.514 ± 0.021 | 0.530 · 0.686 | 0.523 · 0.526 | 0.776 · 0.724 | 0.543 · 0.559 | 0.562 · 0.277 |
