# Disease CNN: CNN + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.538 ± 0.017 | 0.529 ± 0.032 | 0.496 · 0.501 | 0.476 · 0.685 | 0.517 · 0.688 | 0.540 · 0.281 | 0.521 · 0.511 |
| **CNN + ECA, mean pool** | 0.542 ± 0.017 | 0.555 ± 0.019 | 0.475 · 0.532 | 0.528 · 0.686 | 0.499 · 0.678 | 0.518 · 0.287 | 0.523 · 0.526 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + ECA, attention pool** | 0.592 ± 0.016 | 0.486 ± 0.018 | 0.528 · 0.660 | 0.538 · 0.516 | 0.680 · 0.708 | 0.522 · 0.555 | 0.533 · 0.280 |
| **CNN + ECA, mean pool** | 0.590 ± 0.041 | 0.487 ± 0.023 | 0.525 · 0.672 | 0.543 · 0.512 | 0.716 · 0.683 | 0.517 · 0.539 | 0.550 · 0.283 |
