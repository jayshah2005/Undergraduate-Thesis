# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.356 [0.326, 0.400] | 0.089 [0.087, 0.105] | 0.488 · 0.158 | 0.345 · 0.099 | 0.500 · 0.092 | 0.500 · 0.180 | 0.510 · 0.750 |
| **CNN + ECA, mean pool** | 0.467 [0.399, 0.532] | 0.101 [0.087, 0.146] | 0.473 · 0.158 | 0.417 · 0.132 | 0.702 · 0.127 | 0.500 · 0.237 | 0.635 · 0.095 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.516 [0.470, 0.560] | 0.708 [0.668, 0.763] | 0.643 · 0.866 | 0.512 · 0.762 | 0.530 · 0.859 | 0.543 · 0.588 | 0.529 · 0.759 |
| **CNN + ECA, mean pool** | 0.506 [0.464, 0.547] | 0.739 [0.702, 0.786] | 0.645 · 0.905 | 0.500 · 0.747 | 0.584 · 0.863 | 0.439 · 0.635 | 0.499 · 0.782 |
