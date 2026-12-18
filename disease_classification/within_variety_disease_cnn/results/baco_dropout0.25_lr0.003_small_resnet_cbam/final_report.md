# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.574 ± 0.027 | 0.494 ± 0.010 | 0.513 · 0.636 | 0.523 · 0.572 | 0.516 · 0.554 | 0.513 · 0.227 | 0.503 · 0.544 |
| **small ResNet + CBAM, mean pool** | 0.553 ± 0.052 | 0.492 ± 0.022 | 0.543 · 0.651 | 0.495 · 0.572 | 0.500 · 0.488 | 0.488 · 0.215 | 0.500 · 0.547 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.527 ± 0.016 | 0.576 ± 0.022 | 0.564 · 0.720 | 0.498 · 0.601 | 0.498 · 0.581 | 0.524 · 0.638 | 0.453 · 0.472 |
| **small ResNet + CBAM, mean pool** | 0.498 ± 0.019 | 0.543 ± 0.019 | 0.524 · 0.706 | 0.473 · 0.603 | 0.468 · 0.534 | 0.532 · 0.613 | 0.464 · 0.456 |
