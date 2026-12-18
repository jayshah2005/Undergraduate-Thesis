# Disease CNN: CNN + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.1_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN + ECA, attention pool** | 0.530 ± 0.020 | 0.564 ± 0.029 | 0.484 · 0.570 | 0.497 · 0.701 | 0.477 · 0.657 | 0.440 · 0.195 | 0.509 · 0.497 |
| **CNN + ECA, mean pool** | 0.551 ± 0.016 | 0.580 ± 0.020 | 0.482 · 0.579 | 0.500 · 0.715 | 0.480 · 0.632 | 0.492 · 0.239 | 0.509 · 0.495 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + ECA, attention pool** | 0.580 ± 0.037 | 0.482 ± 0.039 | 0.539 · 0.659 | 0.568 · 0.568 | 0.682 · 0.803 | 0.506 · 0.396 | 0.533 · 0.251 |
| **CNN + ECA, mean pool** | 0.520 ± 0.034 | 0.453 ± 0.038 | 0.504 · 0.663 | 0.535 · 0.550 | 0.558 · 0.728 | 0.529 · 0.410 | 0.495 · 0.293 |
