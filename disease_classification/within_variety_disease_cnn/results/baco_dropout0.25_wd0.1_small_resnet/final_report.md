# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_resnet`.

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
| **small ResNet, attention pool** | 0.574 ± 0.026 | 0.495 ± 0.017 | 0.497 · 0.621 | 0.481 · 0.560 | 0.515 · 0.576 | 0.520 · 0.224 | 0.505 · 0.518 |
| **small ResNet, mean pool** | 0.507 ± 0.045 | 0.490 ± 0.040 | 0.538 · 0.684 | 0.450 · 0.531 | 0.499 · 0.513 | 0.490 · 0.253 | 0.471 · 0.464 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.521 ± 0.018 | 0.571 ± 0.033 | 0.492 · 0.762 | 0.481 · 0.601 | 0.463 · 0.530 | 0.540 · 0.649 | 0.505 · 0.486 |
| **small ResNet, mean pool** | 0.511 ± 0.019 | 0.550 ± 0.021 | 0.510 · 0.747 | 0.530 · 0.669 | 0.467 · 0.540 | 0.516 · 0.627 | 0.482 · 0.469 |
