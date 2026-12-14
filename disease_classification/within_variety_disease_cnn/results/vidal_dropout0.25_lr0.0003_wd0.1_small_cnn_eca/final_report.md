# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.464 [0.392, 0.532] | 0.093 [0.086, 0.114] | 0.543 · 0.174 | 0.489 · 0.113 | 0.564 · 0.105 | 0.500 · 0.267 | 0.615 · 0.113 |
| **CNN + ECA, mean pool** | 0.546 [0.486, 0.601] | 0.115 [0.104, 0.157] | 0.671 · 0.188 | 0.386 · 0.109 | 0.723 · 0.196 | 0.500 · 0.286 | 0.698 · 0.197 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.471 [0.429, 0.512] | 0.694 [0.671, 0.732] | 0.559 · 0.866 | 0.500 · 0.693 | 0.500 · 0.862 | 0.467 · 0.611 | 0.529 · 0.774 |
| **CNN + ECA, mean pool** | 0.504 [0.455, 0.550] | 0.716 [0.687, 0.758] | 0.640 · 0.871 | 0.528 · 0.714 | 0.469 · 0.864 | 0.456 · 0.665 | 0.570 · 0.732 |
