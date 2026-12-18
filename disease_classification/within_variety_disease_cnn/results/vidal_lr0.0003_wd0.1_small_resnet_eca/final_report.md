# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.453 ± 0.021 | 0.108 ± 0.021 | 0.503 · 0.246 | 0.437 · 0.135 | 0.541 · 0.079 | 0.515 · 0.333 | 0.506 · 0.083 |
| **small ResNet + ECA, mean pool** | 0.453 ± 0.031 | 0.116 ± 0.029 | 0.501 · 0.250 | 0.549 · 0.187 | 0.545 · 0.111 | 0.484 · 0.227 | 0.500 · 0.104 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.497 ± 0.032 | 0.695 ± 0.024 | 0.572 · 0.867 | 0.541 · 0.697 | 0.500 · 0.860 | 0.526 · 0.619 | 0.527 · 0.740 |
| **small ResNet + ECA, mean pool** | 0.524 ± 0.019 | 0.728 ± 0.023 | 0.598 · 0.876 | 0.578 · 0.713 | 0.499 · 0.857 | 0.535 · 0.668 | 0.556 · 0.752 |
