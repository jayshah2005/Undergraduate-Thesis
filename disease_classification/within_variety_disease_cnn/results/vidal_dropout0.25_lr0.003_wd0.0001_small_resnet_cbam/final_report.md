# Disease CNN: small ResNet + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.457 ± 0.029 | 0.115 ± 0.029 | 0.563 · 0.262 | 0.495 · 0.166 | 0.533 · 0.091 | 0.496 · 0.237 | 0.540 · 0.154 |
| **small ResNet + CBAM, mean pool** | 0.433 ± 0.039 | 0.098 ± 0.012 | 0.512 · 0.345 | 0.444 · 0.117 | 0.496 · 0.125 | 0.515 · 0.240 | 0.527 · 0.081 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + CBAM, attention pool** | 0.512 ± 0.041 | 0.723 ± 0.022 | 0.609 · 0.854 | 0.542 · 0.743 | 0.509 · 0.855 | 0.520 · 0.629 | 0.536 · 0.793 |
| **small ResNet + CBAM, mean pool** | 0.510 ± 0.020 | 0.730 ± 0.011 | 0.637 · 0.891 | 0.530 · 0.761 | 0.502 · 0.861 | 0.478 · 0.644 | 0.533 · 0.767 |
