# Disease CNN: small ResNet, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_small_resnet`.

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
| **small ResNet, attention pool** | 0.561 ± 0.022 | 0.556 ± 0.025 | 0.512 · 0.576 | 0.496 · 0.708 | 0.465 · 0.631 | 0.485 · 0.248 | 0.545 · 0.504 |
| **small ResNet, mean pool** | 0.522 ± 0.029 | 0.546 ± 0.041 | 0.516 · 0.632 | 0.474 · 0.663 | 0.494 · 0.658 | 0.453 · 0.221 | 0.509 · 0.520 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet, attention pool** | 0.553 ± 0.040 | 0.483 ± 0.028 | 0.523 · 0.659 | 0.563 · 0.535 | 0.568 · 0.613 | 0.518 · 0.412 | 0.580 · 0.258 |
| **small ResNet, mean pool** | 0.525 ± 0.025 | 0.461 ± 0.046 | 0.494 · 0.638 | 0.533 · 0.571 | 0.564 · 0.604 | 0.511 · 0.383 | 0.513 · 0.267 |
