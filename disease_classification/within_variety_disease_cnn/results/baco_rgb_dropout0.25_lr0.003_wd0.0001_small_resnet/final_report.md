# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet, attention pool** | 0.544 ± 0.059 | 0.463 ± 0.045 | 0.483 · 0.559 | 0.512 · 0.577 | 0.487 · 0.436 | 0.457 · 0.183 | 0.509 · 0.422 |
| **small ResNet, mean pool** | 0.525 ± 0.022 | 0.458 ± 0.039 | 0.512 · 0.651 | 0.471 · 0.539 | 0.479 · 0.478 | 0.420 · 0.174 | 0.500 · 0.457 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.536 ± 0.025 | 0.605 ± 0.035 | 0.564 · 0.780 | 0.511 · 0.614 | 0.437 · 0.512 | 0.572 · 0.721 | 0.521 · 0.510 |
| **small ResNet, mean pool** | 0.536 ± 0.015 | 0.603 ± 0.010 | 0.569 · 0.790 | 0.518 · 0.650 | 0.451 · 0.509 | 0.600 · 0.724 | 0.499 · 0.472 |
