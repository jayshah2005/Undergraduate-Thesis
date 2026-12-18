# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN, attention pool** | 0.447 ± 0.052 | 0.097 ± 0.009 | 0.484 · 0.231 | 0.430 · 0.154 | 0.536 · 0.105 | 0.496 · 0.240 | 0.583 · 0.113 |
| **CNN, mean pool** | 0.428 ± 0.031 | 0.106 ± 0.019 | 0.486 · 0.175 | 0.494 · 0.163 | 0.513 · 0.091 | 0.496 · 0.264 | 0.473 · 0.174 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.500 ± 0.034 | 0.717 ± 0.014 | 0.579 · 0.850 | 0.549 · 0.725 | 0.493 · 0.851 | 0.499 · 0.600 | 0.529 · 0.756 |
| **CNN, mean pool** | 0.527 ± 0.046 | 0.719 ± 0.033 | 0.565 · 0.836 | 0.624 · 0.716 | 0.499 · 0.861 | 0.519 · 0.626 | 0.548 · 0.737 |
