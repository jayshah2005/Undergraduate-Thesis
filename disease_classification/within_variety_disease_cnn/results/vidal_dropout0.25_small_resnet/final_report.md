# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet, attention pool** | 0.484 ± 0.046 | 0.112 ± 0.021 | 0.528 · 0.299 | 0.439 · 0.141 | 0.596 · 0.090 | 0.508 · 0.197 | 0.515 · 0.151 |
| **small ResNet, mean pool** | 0.431 ± 0.028 | 0.097 ± 0.019 | 0.514 · 0.240 | 0.439 · 0.146 | 0.517 · 0.117 | 0.486 · 0.191 | 0.548 · 0.144 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.511 ± 0.027 | 0.728 ± 0.025 | 0.579 · 0.861 | 0.525 · 0.740 | 0.515 · 0.833 | 0.485 · 0.577 | 0.523 · 0.755 |
| **small ResNet, mean pool** | 0.518 ± 0.030 | 0.728 ± 0.030 | 0.571 · 0.858 | 0.545 · 0.730 | 0.550 · 0.865 | 0.511 · 0.632 | 0.533 · 0.743 |
