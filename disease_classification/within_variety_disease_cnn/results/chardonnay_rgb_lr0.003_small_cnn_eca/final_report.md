# Disease CNN: CNN + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.548 ± 0.034 | 0.544 ± 0.038 | 0.470 · 0.510 | 0.522 · 0.694 | 0.574 · 0.732 | 0.525 · 0.276 | 0.528 · 0.529 |
| **CNN + ECA, mean pool** | 0.548 ± 0.022 | 0.555 ± 0.014 | 0.469 · 0.548 | 0.513 · 0.700 | 0.489 · 0.668 | 0.528 · 0.264 | 0.521 · 0.518 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + ECA, attention pool** | 0.598 ± 0.016 | 0.493 ± 0.013 | 0.543 · 0.689 | 0.547 · 0.527 | 0.750 · 0.768 | 0.546 · 0.548 | 0.550 · 0.271 |
| **CNN + ECA, mean pool** | 0.582 ± 0.025 | 0.488 ± 0.012 | 0.567 · 0.680 | 0.530 · 0.526 | 0.731 · 0.732 | 0.530 · 0.534 | 0.525 · 0.271 |
