# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet + ECA, attention pool** | 0.451 ± 0.034 | 0.115 ± 0.023 | 0.514 · 0.236 | 0.446 · 0.146 | 0.587 · 0.109 | 0.542 · 0.298 | 0.517 · 0.053 |
| **small ResNet + ECA, mean pool** | 0.455 ± 0.027 | 0.108 ± 0.007 | 0.504 · 0.252 | 0.490 · 0.176 | 0.605 · 0.105 | 0.492 · 0.202 | 0.506 · 0.068 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.488 ± 0.016 | 0.701 ± 0.020 | 0.600 · 0.866 | 0.521 · 0.702 | 0.501 · 0.858 | 0.475 · 0.617 | 0.546 · 0.749 |
| **small ResNet + ECA, mean pool** | 0.516 ± 0.025 | 0.724 ± 0.014 | 0.603 · 0.864 | 0.565 · 0.735 | 0.507 · 0.857 | 0.534 · 0.633 | 0.510 · 0.754 |
