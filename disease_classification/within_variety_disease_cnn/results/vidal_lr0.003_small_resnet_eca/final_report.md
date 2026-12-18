# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet + ECA, attention pool** | 0.453 ± 0.037 | 0.105 ± 0.015 | 0.598 · 0.245 | 0.430 · 0.146 | 0.533 · 0.122 | 0.514 · 0.268 | 0.517 · 0.191 |
| **small ResNet + ECA, mean pool** | 0.412 ± 0.042 | 0.088 ± 0.007 | 0.463 · 0.236 | 0.392 · 0.118 | 0.538 · 0.096 | 0.486 · 0.177 | 0.529 · 0.080 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.529 ± 0.044 | 0.726 ± 0.025 | 0.611 · 0.854 | 0.547 · 0.753 | 0.523 · 0.854 | 0.502 · 0.623 | 0.571 · 0.762 |
| **small ResNet + ECA, mean pool** | 0.525 ± 0.033 | 0.743 ± 0.020 | 0.639 · 0.892 | 0.566 · 0.763 | 0.493 · 0.858 | 0.482 · 0.623 | 0.549 · 0.769 |
