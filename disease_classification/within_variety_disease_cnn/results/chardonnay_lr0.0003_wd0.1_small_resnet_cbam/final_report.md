# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet + CBAM, attention pool** | 0.538 ± 0.020 | 0.542 ± 0.015 | 0.525 · 0.643 | 0.485 · 0.664 | 0.486 · 0.650 | 0.465 · 0.237 | 0.516 · 0.499 |
| **small ResNet + CBAM, mean pool** | 0.527 ± 0.026 | 0.522 ± 0.014 | 0.506 · 0.582 | 0.506 · 0.718 | 0.483 · 0.662 | 0.407 · 0.185 | 0.531 · 0.500 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + CBAM, attention pool** | 0.546 ± 0.022 | 0.472 ± 0.056 | 0.544 · 0.669 | 0.543 · 0.528 | 0.559 · 0.647 | 0.483 · 0.397 | 0.520 · 0.252 |
| **small ResNet + CBAM, mean pool** | 0.526 ± 0.034 | 0.467 ± 0.020 | 0.542 · 0.668 | 0.588 · 0.553 | 0.512 · 0.704 | 0.511 · 0.421 | 0.518 · 0.239 |
