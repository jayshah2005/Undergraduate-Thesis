# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.484 [0.406, 0.566] | 0.103 [0.087, 0.146] | 0.527 · 0.259 | 0.477 · 0.114 | 0.450 · 0.077 | 0.500 · 0.389 | 0.688 · 0.201 |
| **small ResNet + ECA, mean pool** | 0.475 [0.425, 0.521] | 0.099 [0.088, 0.129] | 0.500 · 0.261 | 0.504 · 0.132 | 0.713 · 0.102 | 0.464 · 0.210 | 0.510 · 0.086 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.505 [0.455, 0.552] | 0.699 [0.670, 0.739] | 0.682 · 0.877 | 0.500 · 0.707 | 0.469 · 0.854 | 0.484 · 0.595 | 0.553 · 0.744 |
| **small ResNet + ECA, mean pool** | 0.544 [0.487, 0.598] | 0.778 [0.736, 0.823] | 0.612 · 0.887 | 0.592 · 0.768 | 0.530 · 0.860 | 0.508 · 0.640 | 0.585 · 0.805 |
