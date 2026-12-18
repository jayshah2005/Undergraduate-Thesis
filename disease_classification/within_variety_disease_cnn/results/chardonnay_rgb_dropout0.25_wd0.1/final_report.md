# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_wd0.1`.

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
| **CNN, attention pool** | 0.542 ± 0.013 | 0.541 ± 0.034 | 0.491 · 0.569 | 0.490 · 0.671 | 0.510 · 0.685 | 0.522 · 0.266 | 0.495 · 0.513 |
| **CNN, mean pool** | 0.552 ± 0.013 | 0.540 ± 0.008 | 0.529 · 0.573 | 0.486 · 0.653 | 0.455 · 0.652 | 0.507 · 0.251 | 0.553 · 0.540 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.586 ± 0.019 | 0.479 ± 0.029 | 0.521 · 0.678 | 0.533 · 0.523 | 0.739 · 0.684 | 0.507 · 0.510 | 0.527 · 0.270 |
| **CNN, mean pool** | 0.587 ± 0.034 | 0.485 ± 0.032 | 0.566 · 0.688 | 0.545 · 0.528 | 0.702 · 0.636 | 0.559 · 0.513 | 0.545 · 0.261 |
