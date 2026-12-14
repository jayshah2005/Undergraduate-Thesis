# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.430 [0.359, 0.506] | 0.093 [0.083, 0.137] | 0.505 · 0.172 | 0.466 · 0.112 | 0.638 · 0.157 | 0.488 · 0.242 | 0.500 · 0.056 |
| **small ResNet + ECA, mean pool** | 0.420 [0.385, 0.465] | 0.103 [0.092, 0.136] | 0.500 · 0.424 | 0.333 · 0.106 | 0.638 · 0.111 | 0.488 · 0.183 | 0.500 · 0.063 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.478 [0.429, 0.523] | 0.714 [0.680, 0.758] | 0.544 · 0.873 | 0.500 · 0.730 | 0.500 · 0.860 | 0.484 · 0.612 | 0.541 · 0.761 |
| **small ResNet + ECA, mean pool** | 0.474 [0.425, 0.518] | 0.743 [0.706, 0.789] | 0.539 · 0.872 | 0.500 · 0.736 | 0.469 · 0.868 | 0.484 · 0.613 | 0.513 · 0.741 |
