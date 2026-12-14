# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.391 [0.331, 0.451] | 0.094 [0.083, 0.136] | 0.475 · 0.191 | 0.348 · 0.109 | 0.500 · 0.113 | 0.500 · 0.302 | 0.510 · 0.048 |
| **CNN + ECA, mean pool** | 0.363 [0.328, 0.408] | 0.091 [0.085, 0.116] | 0.442 · 0.171 | 0.345 · 0.121 | 0.585 · 0.097 | 0.500 · 0.251 | 0.500 · 0.118 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.496 [0.455, 0.536] | 0.722 [0.689, 0.766] | 0.682 · 0.897 | 0.512 · 0.733 | 0.481 · 0.858 | 0.463 · 0.588 | 0.499 · 0.777 |
| **CNN + ECA, mean pool** | 0.534 [0.483, 0.585] | 0.743 [0.706, 0.794] | 0.697 · 0.887 | 0.521 · 0.725 | 0.577 · 0.850 | 0.456 · 0.672 | 0.498 · 0.773 |
