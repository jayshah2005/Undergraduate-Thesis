# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003`.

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
| **CNN, attention pool** | 0.427 [0.376, 0.479] | 0.094 [0.085, 0.127] | 0.487 · 0.141 | 0.504 · 0.167 | 0.521 · 0.081 | 0.500 · 0.183 | 0.521 · 0.303 |
| **CNN, mean pool** | 0.421 [0.366, 0.472] | 0.092 [0.087, 0.112] | 0.487 · 0.274 | 0.504 · 0.167 | 0.511 · 0.072 | 0.488 · 0.224 | 0.510 · 0.075 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.538 [0.482, 0.590] | 0.746 [0.706, 0.797] | 0.643 · 0.884 | 0.608 · 0.748 | 0.584 · 0.859 | 0.450 · 0.634 | 0.513 · 0.806 |
| **CNN, mean pool** | 0.518 [0.471, 0.565] | 0.722 [0.684, 0.769] | 0.645 · 0.879 | 0.568 · 0.749 | 0.554 · 0.865 | 0.456 · 0.611 | 0.529 · 0.735 |
