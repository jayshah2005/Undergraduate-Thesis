# Disease CNN: small ResNet + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet + CBAM, attention pool** | 0.440 ± 0.028 | 0.100 ± 0.019 | 0.535 · 0.336 | 0.477 · 0.124 | 0.528 · 0.108 | 0.536 · 0.299 | 0.490 · 0.094 |
| **small ResNet + CBAM, mean pool** | 0.450 ± 0.032 | 0.108 ± 0.012 | 0.502 · 0.162 | 0.427 · 0.128 | 0.555 · 0.097 | 0.533 · 0.285 | 0.421 · 0.053 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + CBAM, attention pool** | 0.511 ± 0.021 | 0.717 ± 0.011 | 0.618 · 0.871 | 0.550 · 0.676 | 0.494 · 0.829 | 0.510 · 0.632 | 0.544 · 0.762 |
| **small ResNet + CBAM, mean pool** | 0.526 ± 0.041 | 0.728 ± 0.026 | 0.598 · 0.882 | 0.537 · 0.720 | 0.540 · 0.857 | 0.556 · 0.639 | 0.522 · 0.735 |
