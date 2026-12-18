# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_wd0.0001`.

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
| **CNN, attention pool** | 0.537 ± 0.014 | 0.533 ± 0.033 | 0.457 · 0.568 | 0.487 · 0.662 | 0.510 · 0.680 | 0.497 · 0.252 | 0.538 · 0.513 |
| **CNN, mean pool** | 0.549 ± 0.030 | 0.549 ± 0.023 | 0.474 · 0.589 | 0.508 · 0.681 | 0.493 · 0.645 | 0.490 · 0.254 | 0.562 · 0.535 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.584 ± 0.027 | 0.468 ± 0.033 | 0.524 · 0.678 | 0.530 · 0.524 | 0.684 · 0.584 | 0.514 · 0.514 | 0.542 · 0.271 |
| **CNN, mean pool** | 0.576 ± 0.031 | 0.491 ± 0.025 | 0.563 · 0.682 | 0.537 · 0.528 | 0.670 · 0.620 | 0.523 · 0.505 | 0.535 · 0.274 |
