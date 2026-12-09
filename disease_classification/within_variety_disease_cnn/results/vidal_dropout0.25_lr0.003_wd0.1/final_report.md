# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1`.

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
| **CNN, attention pool** | 0.477 [0.417, 0.539] | 0.099 [0.090, 0.129] | 0.498 · 0.301 | 0.462 · 0.159 | 0.532 · 0.095 | 0.500 · 0.186 | 0.438 · 0.103 |
| **CNN, mean pool** | 0.465 [0.417, 0.512] | 0.102 [0.095, 0.132] | 0.500 · 0.251 | 0.580 · 0.157 | 0.564 · 0.113 | 0.500 · 0.292 | 0.521 · 0.129 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.479 [0.438, 0.517] | 0.720 [0.688, 0.765] | 0.629 · 0.866 | 0.500 · 0.735 | 0.530 · 0.855 | 0.415 · 0.618 | 0.500 · 0.760 |
| **CNN, mean pool** | 0.548 [0.495, 0.598] | 0.732 [0.697, 0.780] | 0.632 · 0.872 | 0.595 · 0.750 | 0.572 · 0.861 | 0.456 · 0.632 | 0.585 · 0.781 |
