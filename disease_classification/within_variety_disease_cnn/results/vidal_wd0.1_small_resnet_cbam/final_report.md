# Disease CNN: small ResNet + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet + CBAM, attention pool** | 0.443 [0.374, 0.509] | 0.102 [0.086, 0.144] | 0.615 · 0.194 | 0.371 · 0.121 | 0.535 · 0.094 | 0.500 · 0.282 | 0.500 · 0.060 |
| **small ResNet + CBAM, mean pool** | 0.434 [0.380, 0.488] | 0.110 [0.092, 0.173] | 0.545 · 0.334 | 0.436 · 0.116 | 0.585 · 0.100 | 0.500 · 0.273 | 0.500 · 0.040 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + CBAM, attention pool** | 0.518 [0.469, 0.564] | 0.714 [0.680, 0.759] | 0.632 · 0.898 | 0.540 · 0.736 | 0.500 · 0.863 | 0.564 · 0.634 | 0.585 · 0.790 |
| **small ResNet + CBAM, mean pool** | 0.510 [0.465, 0.554] | 0.728 [0.695, 0.773] | 0.658 · 0.884 | 0.540 · 0.743 | 0.469 · 0.862 | 0.508 · 0.651 | 0.558 · 0.794 |
