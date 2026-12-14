# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + ECA, attention pool** | 0.423 [0.377, 0.476] | 0.096 [0.086, 0.137] | 0.538 · 0.267 | 0.386 · 0.105 | 0.511 · 0.284 | 0.500 · 0.242 | 0.688 · 0.111 |
| **CNN + ECA, mean pool** | 0.428 [0.376, 0.482] | 0.095 [0.083, 0.138] | 0.453 · 0.172 | 0.420 · 0.111 | 0.713 · 0.237 | 0.488 · 0.251 | 0.583 · 0.113 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.495 [0.456, 0.531] | 0.719 [0.688, 0.757] | 0.632 · 0.872 | 0.556 · 0.776 | 0.500 · 0.858 | 0.491 · 0.624 | 0.514 · 0.710 |
| **CNN + ECA, mean pool** | 0.530 [0.486, 0.575] | 0.723 [0.691, 0.771] | 0.684 · 0.888 | 0.524 · 0.726 | 0.542 · 0.854 | 0.532 · 0.651 | 0.529 · 0.717 |
