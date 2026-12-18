# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.454 ± 0.061 | 0.104 ± 0.021 | 0.509 · 0.292 | 0.492 · 0.117 | 0.526 · 0.129 | 0.497 · 0.205 | 0.483 · 0.085 |
| **small ResNet, mean pool** | 0.451 ± 0.037 | 0.116 ± 0.023 | 0.523 · 0.230 | 0.456 · 0.171 | 0.492 · 0.062 | 0.482 · 0.186 | 0.494 · 0.109 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.502 ± 0.033 | 0.723 ± 0.011 | 0.563 · 0.846 | 0.496 · 0.701 | 0.556 · 0.853 | 0.515 · 0.633 | 0.519 · 0.733 |
| **small ResNet, mean pool** | 0.533 ± 0.036 | 0.730 ± 0.022 | 0.627 · 0.879 | 0.598 · 0.733 | 0.530 · 0.863 | 0.510 · 0.601 | 0.527 · 0.771 |
