# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.409 [0.362, 0.460] | 0.096 [0.089, 0.121] | 0.512 · 0.282 | 0.367 · 0.122 | 0.461 · 0.068 | 0.500 · 0.251 | 0.500 · 0.091 |
| **small ResNet + ECA, mean pool** | 0.444 [0.388, 0.512] | 0.095 [0.087, 0.120] | 0.384 · 0.156 | 0.371 · 0.109 | 0.649 · 0.093 | 0.551 · 0.256 | 0.750 · 0.183 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.576 [0.520, 0.630] | 0.745 [0.697, 0.801] | 0.658 · 0.867 | 0.628 · 0.749 | 0.530 · 0.861 | 0.519 · 0.585 | 0.654 · 0.800 |
| **small ResNet + ECA, mean pool** | 0.545 [0.490, 0.599] | 0.753 [0.709, 0.803] | 0.640 · 0.891 | 0.623 · 0.777 | 0.518 · 0.853 | 0.536 · 0.629 | 0.557 · 0.797 |
