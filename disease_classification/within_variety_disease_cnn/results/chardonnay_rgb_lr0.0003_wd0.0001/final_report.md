# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_wd0.0001`.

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
| **CNN, attention pool** | 0.556 ± 0.036 | 0.550 ± 0.026 | 0.515 · 0.556 | 0.519 · 0.703 | 0.507 · 0.691 | 0.510 · 0.266 | 0.520 · 0.506 |
| **CNN, mean pool** | 0.538 ± 0.031 | 0.551 ± 0.025 | 0.471 · 0.568 | 0.541 · 0.714 | 0.510 · 0.663 | 0.520 · 0.334 | 0.522 · 0.501 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.576 ± 0.039 | 0.481 ± 0.027 | 0.554 · 0.676 | 0.530 · 0.535 | 0.676 · 0.684 | 0.535 · 0.543 | 0.525 · 0.255 |
| **CNN, mean pool** | 0.573 ± 0.013 | 0.489 ± 0.027 | 0.551 · 0.677 | 0.520 · 0.527 | 0.711 · 0.687 | 0.504 · 0.530 | 0.575 · 0.256 |
