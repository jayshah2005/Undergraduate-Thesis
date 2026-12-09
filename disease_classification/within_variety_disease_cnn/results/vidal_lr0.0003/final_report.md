# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003`.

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
| **CNN, attention pool** | 0.399 [0.338, 0.463] | 0.094 [0.081, 0.158] | 0.575 · 0.168 | 0.333 · 0.125 | 0.574 · 0.097 | 0.488 · 0.283 | 0.500 · 0.081 |
| **CNN, mean pool** | 0.455 [0.392, 0.516] | 0.103 [0.091, 0.135] | 0.532 · 0.141 | 0.504 · 0.123 | 0.660 · 0.142 | 0.500 · 0.220 | 0.500 · 0.162 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.492 [0.449, 0.534] | 0.712 [0.682, 0.756] | 0.684 · 0.883 | 0.512 · 0.709 | 0.481 · 0.862 | 0.484 · 0.641 | 0.499 · 0.746 |
| **CNN, mean pool** | 0.495 [0.451, 0.540] | 0.714 [0.681, 0.760] | 0.671 · 0.884 | 0.552 · 0.713 | 0.469 · 0.842 | 0.433 · 0.645 | 0.529 · 0.770 |
