# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.462 [0.393, 0.533] | 0.086 [0.082, 0.105] | 0.518 · 0.274 | 0.576 · 0.171 | 0.638 · 0.076 | 0.500 · 0.183 | 0.510 · 0.059 |
| **CNN + ECA, mean pool** | 0.386 [0.332, 0.438] | 0.085 [0.082, 0.098] | 0.389 · 0.114 | 0.420 · 0.115 | 0.596 · 0.098 | 0.500 · 0.260 | 0.510 · 0.079 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.531 [0.478, 0.580] | 0.723 [0.686, 0.773] | 0.629 · 0.870 | 0.524 · 0.729 | 0.542 · 0.855 | 0.525 · 0.590 | 0.586 · 0.750 |
| **CNN + ECA, mean pool** | 0.533 [0.484, 0.580] | 0.743 [0.703, 0.791] | 0.658 · 0.885 | 0.592 · 0.740 | 0.572 · 0.863 | 0.456 · 0.649 | 0.499 · 0.759 |
