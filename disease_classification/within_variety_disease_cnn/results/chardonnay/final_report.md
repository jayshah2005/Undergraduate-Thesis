# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN, attention pool** | 0.536 ± 0.028 | 0.573 ± 0.013 | 0.513 · 0.645 | 0.497 · 0.707 | 0.492 · 0.684 | 0.417 · 0.167 | 0.513 · 0.490 |
| **CNN, mean pool** | 0.548 ± 0.023 | 0.560 ± 0.028 | 0.529 · 0.605 | 0.496 · 0.686 | 0.471 · 0.640 | 0.472 · 0.189 | 0.535 · 0.510 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.520 ± 0.050 | 0.445 ± 0.021 | 0.558 · 0.677 | 0.552 · 0.542 | 0.560 · 0.458 | 0.517 · 0.378 | 0.510 · 0.256 |
| **CNN, mean pool** | 0.546 ± 0.018 | 0.451 ± 0.040 | 0.529 · 0.666 | 0.558 · 0.583 | 0.630 · 0.601 | 0.512 · 0.374 | 0.510 · 0.250 |
