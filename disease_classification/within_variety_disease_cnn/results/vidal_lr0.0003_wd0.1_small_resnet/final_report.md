# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet, attention pool** | 0.449 ± 0.027 | 0.111 ± 0.018 | 0.499 · 0.223 | 0.479 · 0.164 | 0.476 · 0.058 | 0.527 · 0.304 | 0.548 · 0.069 |
| **small ResNet, mean pool** | 0.474 ± 0.058 | 0.114 ± 0.016 | 0.497 · 0.206 | 0.480 · 0.190 | 0.503 · 0.104 | 0.523 · 0.255 | 0.498 · 0.058 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.507 ± 0.022 | 0.714 ± 0.023 | 0.557 · 0.865 | 0.596 · 0.710 | 0.527 · 0.868 | 0.491 · 0.638 | 0.520 · 0.738 |
| **small ResNet, mean pool** | 0.491 ± 0.025 | 0.715 ± 0.015 | 0.562 · 0.858 | 0.537 · 0.728 | 0.502 · 0.862 | 0.515 · 0.623 | 0.516 · 0.756 |
