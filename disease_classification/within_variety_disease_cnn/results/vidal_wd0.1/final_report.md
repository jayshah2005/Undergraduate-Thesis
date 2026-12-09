# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.1`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN, attention pool** | 0.383 [0.326, 0.448] | 0.087 [0.080, 0.116] | 0.525 · 0.175 | 0.356 · 0.106 | 0.472 · 0.096 | 0.500 · 0.306 | 0.521 · 0.127 |
| **CNN, mean pool** | 0.450 [0.415, 0.498] | 0.092 [0.088, 0.109] | 0.477 · 0.240 | 0.492 · 0.158 | 0.606 · 0.096 | 0.500 · 0.256 | 0.719 · 0.134 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.495 [0.448, 0.543] | 0.718 [0.682, 0.765] | 0.618 · 0.883 | 0.524 · 0.747 | 0.469 · 0.872 | 0.519 · 0.628 | 0.542 · 0.758 |
| **CNN, mean pool** | 0.519 [0.472, 0.565] | 0.728 [0.692, 0.776] | 0.658 · 0.887 | 0.536 · 0.741 | 0.542 · 0.859 | 0.474 · 0.613 | 0.543 · 0.795 |
