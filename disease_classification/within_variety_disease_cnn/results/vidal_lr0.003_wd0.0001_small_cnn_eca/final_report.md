# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.371 [0.308, 0.439] | 0.080 [0.078, 0.093] | 0.478 · 0.162 | 0.451 · 0.117 | 0.344 · 0.049 | 0.500 · 0.243 | 0.531 · 0.229 |
| **CNN + ECA, mean pool** | 0.441 [0.427, 0.454] | 0.103 [0.098, 0.122] | 0.500 · 0.335 | 0.489 · 0.101 | 0.585 · 0.089 | 0.500 · 0.312 | 0.510 · 0.058 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.513 [0.478, 0.547] | 0.713 [0.678, 0.762] | 0.645 · 0.885 | 0.500 · 0.710 | 0.566 · 0.853 | 0.532 · 0.632 | 0.500 · 0.750 |
| **CNN + ECA, mean pool** | 0.510 [0.465, 0.553] | 0.730 [0.694, 0.778] | 0.645 · 0.875 | 0.568 · 0.741 | 0.530 · 0.854 | 0.502 · 0.625 | 0.500 · 0.799 |
