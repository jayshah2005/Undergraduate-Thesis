# Disease CNN: CNN + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.563 ± 0.020 | 0.555 ± 0.020 | 0.512 · 0.575 | 0.492 · 0.685 | 0.495 · 0.686 | 0.475 · 0.197 | 0.568 · 0.524 |
| **CNN + ECA, mean pool** | 0.546 ± 0.026 | 0.561 ± 0.022 | 0.485 · 0.549 | 0.471 · 0.654 | 0.498 · 0.636 | 0.480 · 0.219 | 0.561 · 0.518 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + ECA, attention pool** | 0.554 ± 0.027 | 0.453 ± 0.032 | 0.531 · 0.654 | 0.555 · 0.544 | 0.594 · 0.634 | 0.512 · 0.390 | 0.512 · 0.268 |
| **CNN + ECA, mean pool** | 0.524 ± 0.025 | 0.486 ± 0.053 | 0.506 · 0.670 | 0.542 · 0.555 | 0.571 · 0.741 | 0.493 · 0.415 | 0.525 · 0.277 |
