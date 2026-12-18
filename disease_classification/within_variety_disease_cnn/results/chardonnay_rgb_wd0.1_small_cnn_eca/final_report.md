# Disease CNN: CNN + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.539 ± 0.019 | 0.542 ± 0.020 | 0.494 · 0.523 | 0.481 · 0.707 | 0.523 · 0.694 | 0.550 · 0.282 | 0.521 · 0.511 |
| **CNN + ECA, mean pool** | 0.533 ± 0.029 | 0.542 ± 0.021 | 0.473 · 0.536 | 0.513 · 0.689 | 0.522 · 0.696 | 0.513 · 0.287 | 0.504 · 0.493 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + ECA, attention pool** | 0.603 ± 0.010 | 0.498 ± 0.022 | 0.528 · 0.676 | 0.545 · 0.518 | 0.719 · 0.735 | 0.528 · 0.552 | 0.545 · 0.282 |
| **CNN + ECA, mean pool** | 0.582 ± 0.040 | 0.490 ± 0.018 | 0.538 · 0.682 | 0.530 · 0.522 | 0.695 · 0.672 | 0.524 · 0.544 | 0.528 · 0.280 |
