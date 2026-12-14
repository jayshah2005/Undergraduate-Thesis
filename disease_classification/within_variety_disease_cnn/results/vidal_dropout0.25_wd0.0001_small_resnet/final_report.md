# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet, attention pool** | 0.471 [0.436, 0.518] | 0.095 [0.088, 0.128] | 0.558 · 0.183 | 0.447 · 0.094 | 0.564 · 0.098 | 0.500 · 0.283 | 0.646 · 0.200 |
| **small ResNet, mean pool** | 0.429 [0.362, 0.507] | 0.105 [0.096, 0.134] | 0.517 · 0.179 | 0.394 · 0.122 | 0.617 · 0.148 | 0.500 · 0.185 | 0.573 · 0.500 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.575 [0.516, 0.632] | 0.757 [0.712, 0.805] | 0.568 · 0.849 | 0.688 · 0.742 | 0.530 · 0.861 | 0.567 · 0.602 | 0.586 · 0.778 |
| **small ResNet, mean pool** | 0.533 [0.480, 0.581] | 0.732 [0.695, 0.782] | 0.684 · 0.880 | 0.521 · 0.727 | 0.518 · 0.852 | 0.525 · 0.648 | 0.570 · 0.782 |
