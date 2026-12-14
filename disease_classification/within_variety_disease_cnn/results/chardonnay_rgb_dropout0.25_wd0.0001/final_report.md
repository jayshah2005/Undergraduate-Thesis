# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_wd0.0001`.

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
| **CNN, attention pool** | 0.561 [0.521, 0.598] | 0.545 [0.502, 0.605] | 0.470 · 0.566 | 0.494 · 0.671 | 0.500 · 0.687 | 0.463 · 0.254 | 0.628 · 0.514 |
| **CNN, mean pool** | 0.562 [0.522, 0.598] | 0.570 [0.523, 0.628] | 0.448 · 0.597 | 0.500 · 0.709 | 0.500 · 0.626 | 0.475 · 0.242 | 0.624 · 0.558 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.601 [0.550, 0.653] | 0.479 [0.413, 0.559] | 0.554 · 0.683 | 0.542 · 0.527 | 0.765 · 0.706 | 0.500 · 0.535 | 0.550 · 0.271 |
| **CNN, mean pool** | 0.596 [0.538, 0.654] | 0.497 [0.423, 0.580] | 0.535 · 0.684 | 0.542 · 0.525 | 0.698 · 0.721 | 0.567 · 0.519 | 0.550 · 0.282 |
