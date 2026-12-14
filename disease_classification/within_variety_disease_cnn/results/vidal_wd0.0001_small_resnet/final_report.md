# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.419 [0.350, 0.481] | 0.128 [0.086, 0.199] | 0.520 · 0.229 | 0.436 · 0.107 | 0.521 · 0.414 | 0.500 · 0.301 | 0.500 · 0.129 |
| **small ResNet, mean pool** | 0.435 [0.364, 0.506] | 0.096 [0.084, 0.126] | 0.483 · 0.183 | 0.515 · 0.178 | 0.511 · 0.064 | 0.500 · 0.185 | 0.573 · 0.150 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.521 [0.474, 0.567] | 0.728 [0.689, 0.776] | 0.656 · 0.885 | 0.500 · 0.776 | 0.566 · 0.858 | 0.519 · 0.639 | 0.543 · 0.721 |
| **small ResNet, mean pool** | 0.531 [0.479, 0.580] | 0.738 [0.697, 0.787] | 0.697 · 0.899 | 0.536 · 0.732 | 0.554 · 0.870 | 0.484 · 0.598 | 0.542 · 0.779 |
