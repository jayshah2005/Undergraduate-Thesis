# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.574 ± 0.027 | 0.503 ± 0.014 | 0.489 · 0.639 | 0.518 · 0.547 | 0.500 · 0.550 | 0.485 · 0.203 | 0.503 · 0.537 |
| **small ResNet + CBAM, mean pool** | 0.552 ± 0.049 | 0.490 ± 0.017 | 0.570 · 0.663 | 0.503 · 0.570 | 0.513 · 0.550 | 0.483 · 0.199 | 0.495 · 0.530 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.522 ± 0.021 | 0.560 ± 0.012 | 0.534 · 0.661 | 0.494 · 0.596 | 0.473 · 0.545 | 0.520 · 0.631 | 0.475 · 0.472 |
| **small ResNet + CBAM, mean pool** | 0.513 ± 0.010 | 0.555 ± 0.023 | 0.513 · 0.687 | 0.515 · 0.610 | 0.486 · 0.546 | 0.524 · 0.625 | 0.441 · 0.463 |
