# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet + CBAM, attention pool** | 0.493 ± 0.061 | 0.452 ± 0.034 | 0.442 · 0.573 | 0.492 · 0.571 | 0.508 · 0.413 | 0.490 · 0.203 | 0.571 · 0.504 |
| **small ResNet + CBAM, mean pool** | 0.482 ± 0.045 | 0.427 ± 0.026 | 0.439 · 0.546 | 0.500 · 0.573 | 0.469 · 0.361 | 0.515 · 0.200 | 0.518 · 0.467 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.508 ± 0.009 | 0.557 ± 0.033 | 0.536 · 0.748 | 0.504 · 0.600 | 0.429 · 0.501 | 0.520 · 0.519 | 0.458 · 0.456 |
| **small ResNet + CBAM, mean pool** | 0.513 ± 0.009 | 0.591 ± 0.024 | 0.594 · 0.787 | 0.510 · 0.619 | 0.438 · 0.512 | 0.528 · 0.619 | 0.444 · 0.431 |
