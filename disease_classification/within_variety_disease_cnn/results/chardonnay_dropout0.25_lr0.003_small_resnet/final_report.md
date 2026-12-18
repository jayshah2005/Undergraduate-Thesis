# Disease CNN: small ResNet, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet, attention pool** | 0.518 ± 0.055 | 0.530 ± 0.048 | 0.486 · 0.537 | 0.519 · 0.725 | 0.475 · 0.661 | 0.443 · 0.190 | 0.501 · 0.517 |
| **small ResNet, mean pool** | 0.534 ± 0.025 | 0.554 ± 0.053 | 0.504 · 0.629 | 0.513 · 0.720 | 0.476 · 0.645 | 0.423 · 0.184 | 0.531 · 0.489 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet, attention pool** | 0.568 ± 0.029 | 0.479 ± 0.030 | 0.532 · 0.653 | 0.557 · 0.546 | 0.725 · 0.697 | 0.513 · 0.414 | 0.537 · 0.278 |
| **small ResNet, mean pool** | 0.567 ± 0.020 | 0.483 ± 0.026 | 0.587 · 0.678 | 0.558 · 0.560 | 0.657 · 0.701 | 0.505 · 0.427 | 0.573 · 0.272 |
