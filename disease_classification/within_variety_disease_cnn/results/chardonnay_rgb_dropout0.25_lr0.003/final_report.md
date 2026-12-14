# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN, attention pool** | 0.567 [0.528, 0.603] | 0.578 [0.534, 0.634] | 0.523 · 0.576 | 0.500 · 0.717 | 0.500 · 0.649 | 0.475 · 0.264 | 0.592 · 0.592 |
| **CNN, mean pool** | 0.552 [0.511, 0.591] | 0.581 [0.533, 0.641] | 0.498 · 0.593 | 0.520 · 0.711 | 0.500 · 0.659 | 0.475 · 0.251 | 0.547 · 0.576 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.615 [0.565, 0.662] | 0.501 [0.431, 0.582] | 0.502 · 0.692 | 0.558 · 0.528 | 0.736 · 0.712 | 0.553 · 0.558 | 0.537 · 0.275 |
| **CNN, mean pool** | 0.625 [0.568, 0.678] | 0.502 [0.430, 0.583] | 0.550 · 0.682 | 0.533 · 0.525 | 0.761 · 0.728 | 0.599 · 0.539 | 0.562 · 0.266 |
