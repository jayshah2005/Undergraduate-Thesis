# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet + ECA, attention pool** | 0.433 [0.365, 0.503] | 0.092 [0.083, 0.126] | 0.445 · 0.403 | 0.538 · 0.117 | 0.628 · 0.121 | 0.500 · 0.311 | 0.510 · 0.102 |
| **small ResNet + ECA, mean pool** | 0.400 [0.345, 0.460] | 0.085 [0.081, 0.103] | 0.453 · 0.150 | 0.364 · 0.102 | 0.511 · 0.083 | 0.500 · 0.169 | 0.531 · 0.106 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.515 [0.468, 0.564] | 0.728 [0.692, 0.778] | 0.645 · 0.871 | 0.528 · 0.732 | 0.493 · 0.858 | 0.508 · 0.618 | 0.569 · 0.794 |
| **small ResNet + ECA, mean pool** | 0.519 [0.467, 0.567] | 0.745 [0.704, 0.791] | 0.645 · 0.903 | 0.528 · 0.744 | 0.523 · 0.860 | 0.456 · 0.621 | 0.570 · 0.783 |
