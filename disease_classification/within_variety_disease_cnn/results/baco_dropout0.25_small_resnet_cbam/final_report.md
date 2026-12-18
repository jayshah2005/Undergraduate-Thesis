# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.561 ± 0.054 | 0.506 ± 0.018 | 0.547 · 0.584 | 0.478 · 0.569 | 0.513 · 0.480 | 0.500 · 0.180 | 0.489 · 0.518 |
| **small ResNet + CBAM, mean pool** | 0.556 ± 0.053 | 0.518 ± 0.033 | 0.512 · 0.649 | 0.507 · 0.566 | 0.531 · 0.513 | 0.500 · 0.203 | 0.511 · 0.515 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.513 ± 0.015 | 0.548 ± 0.018 | 0.499 · 0.689 | 0.518 · 0.611 | 0.487 · 0.542 | 0.496 · 0.572 | 0.497 · 0.489 |
| **small ResNet + CBAM, mean pool** | 0.496 ± 0.034 | 0.541 ± 0.019 | 0.528 · 0.706 | 0.455 · 0.603 | 0.481 · 0.545 | 0.500 · 0.542 | 0.440 · 0.470 |
