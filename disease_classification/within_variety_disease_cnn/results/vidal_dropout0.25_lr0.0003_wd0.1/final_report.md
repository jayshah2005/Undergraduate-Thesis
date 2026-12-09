# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.1`.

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
| **CNN, attention pool** | 0.382 [0.313, 0.461] | 0.083 [0.077, 0.107] | 0.480 · 0.144 | 0.439 · 0.168 | 0.337 · 0.064 | 0.500 · 0.423 | 0.500 · 0.189 |
| **CNN, mean pool** | 0.422 [0.370, 0.478] | 0.097 [0.090, 0.124] | 0.610 · 0.247 | 0.352 · 0.105 | 0.638 · 0.132 | 0.500 · 0.354 | 0.500 · 0.094 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.492 [0.445, 0.534] | 0.717 [0.684, 0.764] | 0.643 · 0.883 | 0.497 · 0.717 | 0.500 · 0.857 | 0.450 · 0.620 | 0.572 · 0.773 |
| **CNN, mean pool** | 0.489 [0.453, 0.526] | 0.702 [0.676, 0.743] | 0.645 · 0.883 | 0.528 · 0.712 | 0.500 · 0.844 | 0.456 · 0.644 | 0.529 · 0.761 |
