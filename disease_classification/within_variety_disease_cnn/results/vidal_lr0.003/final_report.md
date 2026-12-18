# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.003`.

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
| **CNN, attention pool** | 0.435 ± 0.060 | 0.098 ± 0.015 | 0.470 · 0.257 | 0.449 · 0.129 | 0.544 · 0.191 | 0.482 · 0.173 | 0.583 · 0.089 |
| **CNN, mean pool** | 0.408 ± 0.065 | 0.098 ± 0.019 | 0.465 · 0.263 | 0.380 · 0.122 | 0.464 · 0.085 | 0.501 · 0.238 | 0.571 · 0.202 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.517 ± 0.015 | 0.704 ± 0.014 | 0.533 · 0.845 | 0.537 · 0.721 | 0.534 · 0.853 | 0.546 · 0.597 | 0.510 · 0.768 |
| **CNN, mean pool** | 0.516 ± 0.027 | 0.722 ± 0.011 | 0.611 · 0.867 | 0.566 · 0.741 | 0.514 · 0.826 | 0.489 · 0.620 | 0.516 · 0.761 |
