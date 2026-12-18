# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + ECA, attention pool** | 0.422 ± 0.032 | 0.090 ± 0.008 | 0.488 · 0.206 | 0.448 · 0.118 | 0.464 · 0.069 | 0.491 · 0.209 | 0.546 · 0.139 |
| **CNN + ECA, mean pool** | 0.461 ± 0.028 | 0.115 ± 0.018 | 0.520 · 0.264 | 0.459 · 0.152 | 0.554 · 0.117 | 0.499 · 0.252 | 0.546 · 0.171 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.518 ± 0.039 | 0.719 ± 0.023 | 0.592 · 0.874 | 0.583 · 0.752 | 0.514 · 0.846 | 0.466 · 0.606 | 0.533 · 0.701 |
| **CNN + ECA, mean pool** | 0.539 ± 0.007 | 0.737 ± 0.009 | 0.647 · 0.887 | 0.590 · 0.753 | 0.583 · 0.853 | 0.481 · 0.615 | 0.504 · 0.743 |
