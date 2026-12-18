# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet, attention pool** | 0.519 ± 0.061 | 0.482 ± 0.040 | 0.495 · 0.607 | 0.486 · 0.516 | 0.479 · 0.367 | 0.468 · 0.231 | 0.501 · 0.534 |
| **small ResNet, mean pool** | 0.484 ± 0.020 | 0.462 ± 0.024 | 0.511 · 0.607 | 0.452 · 0.518 | 0.500 · 0.449 | 0.440 · 0.261 | 0.493 · 0.506 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.502 ± 0.009 | 0.552 ± 0.016 | 0.499 · 0.731 | 0.485 · 0.584 | 0.449 · 0.511 | 0.544 · 0.663 | 0.452 · 0.462 |
| **small ResNet, mean pool** | 0.520 ± 0.033 | 0.568 ± 0.025 | 0.499 · 0.699 | 0.519 · 0.615 | 0.484 · 0.546 | 0.576 · 0.647 | 0.426 · 0.430 |
