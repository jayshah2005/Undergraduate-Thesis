# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.0001_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.562 ± 0.018 | 0.499 ± 0.010 | 0.534 · 0.623 | 0.476 · 0.536 | 0.521 · 0.559 | 0.490 · 0.242 | 0.500 · 0.537 |
| **small ResNet + CBAM, mean pool** | 0.572 ± 0.028 | 0.492 ± 0.013 | 0.534 · 0.650 | 0.496 · 0.580 | 0.506 · 0.511 | 0.513 · 0.223 | 0.500 · 0.528 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.519 ± 0.014 | 0.564 ± 0.030 | 0.547 · 0.737 | 0.494 · 0.602 | 0.474 · 0.531 | 0.524 · 0.642 | 0.465 · 0.454 |
| **small ResNet + CBAM, mean pool** | 0.509 ± 0.025 | 0.562 ± 0.030 | 0.490 · 0.682 | 0.473 · 0.603 | 0.478 · 0.546 | 0.532 · 0.615 | 0.476 · 0.476 |
