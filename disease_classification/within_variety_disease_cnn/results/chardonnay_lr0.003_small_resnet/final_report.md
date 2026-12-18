# Disease CNN: small ResNet, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet`.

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
| **small ResNet, attention pool** | 0.533 ± 0.028 | 0.548 ± 0.034 | 0.496 · 0.580 | 0.507 · 0.707 | 0.483 · 0.686 | 0.443 · 0.248 | 0.515 · 0.508 |
| **small ResNet, mean pool** | 0.540 ± 0.014 | 0.561 ± 0.035 | 0.505 · 0.675 | 0.492 · 0.692 | 0.495 · 0.666 | 0.475 · 0.193 | 0.525 · 0.512 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet, attention pool** | 0.591 ± 0.028 | 0.480 ± 0.027 | 0.558 · 0.679 | 0.573 · 0.548 | 0.752 · 0.756 | 0.525 · 0.465 | 0.535 · 0.255 |
| **small ResNet, mean pool** | 0.581 ± 0.025 | 0.491 ± 0.027 | 0.514 · 0.674 | 0.552 · 0.555 | 0.655 · 0.651 | 0.520 · 0.432 | 0.537 · 0.255 |
