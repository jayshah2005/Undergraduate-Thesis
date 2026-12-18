# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.475 ± 0.032 | 0.114 ± 0.009 | 0.517 · 0.262 | 0.545 · 0.185 | 0.501 · 0.089 | 0.528 · 0.266 | 0.500 · 0.059 |
| **small ResNet + ECA, mean pool** | 0.462 ± 0.029 | 0.110 ± 0.028 | 0.522 · 0.257 | 0.488 · 0.166 | 0.589 · 0.077 | 0.531 · 0.296 | 0.546 · 0.085 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.507 ± 0.039 | 0.709 ± 0.015 | 0.584 · 0.863 | 0.522 · 0.686 | 0.508 · 0.858 | 0.537 · 0.644 | 0.517 · 0.740 |
| **small ResNet + ECA, mean pool** | 0.520 ± 0.055 | 0.720 ± 0.028 | 0.638 · 0.892 | 0.535 · 0.709 | 0.522 · 0.865 | 0.503 · 0.642 | 0.541 · 0.747 |
