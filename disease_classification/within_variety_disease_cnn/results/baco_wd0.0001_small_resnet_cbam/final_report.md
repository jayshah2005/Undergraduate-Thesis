# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + CBAM, attention pool** | 0.567 ± 0.056 | 0.496 ± 0.011 | 0.570 · 0.661 | 0.505 · 0.557 | 0.505 · 0.515 | 0.500 · 0.201 | 0.506 · 0.492 |
| **small ResNet + CBAM, mean pool** | 0.541 ± 0.040 | 0.506 ± 0.009 | 0.546 · 0.677 | 0.503 · 0.557 | 0.499 · 0.498 | 0.495 · 0.210 | 0.499 · 0.517 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.502 ± 0.019 | 0.553 ± 0.026 | 0.501 · 0.694 | 0.513 · 0.625 | 0.486 · 0.533 | 0.520 · 0.595 | 0.438 · 0.465 |
| **small ResNet + CBAM, mean pool** | 0.503 ± 0.018 | 0.550 ± 0.024 | 0.544 · 0.716 | 0.506 · 0.606 | 0.461 · 0.523 | 0.512 · 0.587 | 0.451 · 0.510 |
