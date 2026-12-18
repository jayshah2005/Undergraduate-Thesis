# Disease CNN: small ResNet + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.429 ± 0.035 | 0.093 ± 0.009 | 0.520 · 0.371 | 0.473 · 0.135 | 0.501 · 0.106 | 0.491 · 0.259 | 0.535 · 0.094 |
| **small ResNet + CBAM, mean pool** | 0.465 ± 0.039 | 0.121 ± 0.025 | 0.502 · 0.161 | 0.422 · 0.125 | 0.535 · 0.112 | 0.591 · 0.337 | 0.450 · 0.054 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + CBAM, attention pool** | 0.513 ± 0.030 | 0.718 ± 0.013 | 0.618 · 0.882 | 0.569 · 0.667 | 0.494 · 0.829 | 0.519 · 0.633 | 0.536 · 0.753 |
| **small ResNet + CBAM, mean pool** | 0.525 ± 0.047 | 0.722 ± 0.028 | 0.621 · 0.879 | 0.548 · 0.732 | 0.529 · 0.856 | 0.525 · 0.649 | 0.527 · 0.731 |
