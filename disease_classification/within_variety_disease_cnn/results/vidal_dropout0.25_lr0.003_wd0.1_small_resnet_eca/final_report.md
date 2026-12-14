# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.430 [0.373, 0.490] | 0.096 [0.084, 0.128] | 0.512 · 0.368 | 0.375 · 0.104 | 0.429 · 0.069 | 0.488 · 0.255 | 0.604 · 0.600 |
| **small ResNet + ECA, mean pool** | 0.514 [0.457, 0.562] | 0.102 [0.094, 0.133] | 0.601 · 0.184 | 0.489 · 0.095 | 0.649 · 0.111 | 0.500 · 0.212 | 0.750 · 0.167 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.528 [0.473, 0.578] | 0.723 [0.682, 0.777] | 0.601 · 0.855 | 0.512 · 0.732 | 0.530 · 0.860 | 0.588 · 0.633 | 0.569 · 0.782 |
| **small ResNet + ECA, mean pool** | 0.498 [0.451, 0.542] | 0.735 [0.702, 0.773] | 0.614 · 0.872 | 0.500 · 0.754 | 0.518 · 0.851 | 0.508 · 0.648 | 0.512 · 0.783 |
