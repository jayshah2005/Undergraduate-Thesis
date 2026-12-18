# Disease CNN: small ResNet + ECA, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet + ECA, attention pool** | 0.487 ± 0.057 | 0.433 ± 0.052 | 0.458 · 0.609 | 0.495 · 0.529 | 0.483 · 0.381 | 0.413 · 0.205 | 0.501 · 0.419 |
| **small ResNet + ECA, mean pool** | 0.484 ± 0.070 | 0.424 ± 0.048 | 0.435 · 0.586 | 0.464 · 0.549 | 0.504 · 0.330 | 0.458 · 0.302 | 0.496 · 0.419 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.536 ± 0.022 | 0.585 ± 0.015 | 0.589 · 0.770 | 0.503 · 0.627 | 0.431 · 0.496 | 0.608 · 0.769 | 0.492 · 0.486 |
| **small ResNet + ECA, mean pool** | 0.523 ± 0.014 | 0.599 ± 0.008 | 0.573 · 0.782 | 0.497 · 0.613 | 0.408 · 0.493 | 0.568 · 0.678 | 0.459 · 0.496 |
