# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.388 [0.332, 0.449] | 0.083 [0.078, 0.099] | 0.596 · 0.262 | 0.364 · 0.103 | 0.408 · 0.055 | 0.500 · 0.256 | 0.521 · 0.129 |
| **CNN + ECA, mean pool** | 0.436 [0.373, 0.511] | 0.102 [0.086, 0.167] | 0.527 · 0.168 | 0.383 · 0.112 | 0.681 · 0.233 | 0.500 · 0.252 | 0.573 · 0.142 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.502 [0.459, 0.549] | 0.725 [0.692, 0.764] | 0.632 · 0.871 | 0.556 · 0.779 | 0.500 · 0.858 | 0.467 · 0.660 | 0.571 · 0.741 |
| **CNN + ECA, mean pool** | 0.524 [0.481, 0.568] | 0.716 [0.685, 0.762] | 0.632 · 0.866 | 0.540 · 0.730 | 0.542 · 0.854 | 0.549 · 0.658 | 0.529 · 0.700 |
