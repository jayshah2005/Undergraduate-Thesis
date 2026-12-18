# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.527 ± 0.056 | 0.481 ± 0.024 | 0.535 · 0.630 | 0.500 · 0.544 | 0.499 · 0.423 | 0.480 · 0.214 | 0.499 · 0.521 |
| **small ResNet + CBAM, mean pool** | 0.535 ± 0.029 | 0.486 ± 0.023 | 0.558 · 0.649 | 0.504 · 0.559 | 0.519 · 0.539 | 0.463 · 0.218 | 0.526 · 0.523 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.493 ± 0.016 | 0.540 ± 0.012 | 0.472 · 0.696 | 0.506 · 0.618 | 0.457 · 0.532 | 0.512 · 0.607 | 0.495 · 0.477 |
| **small ResNet + CBAM, mean pool** | 0.500 ± 0.021 | 0.541 ± 0.015 | 0.518 · 0.722 | 0.500 · 0.589 | 0.466 · 0.537 | 0.500 · 0.559 | 0.477 · 0.494 |
