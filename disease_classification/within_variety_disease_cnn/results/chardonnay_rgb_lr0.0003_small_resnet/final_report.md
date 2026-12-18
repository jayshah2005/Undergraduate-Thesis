# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet, attention pool** | 0.564 ± 0.025 | 0.565 ± 0.038 | 0.484 · 0.581 | 0.484 · 0.630 | 0.517 · 0.678 | 0.520 · 0.294 | 0.536 · 0.499 |
| **small ResNet, mean pool** | 0.562 ± 0.015 | 0.545 ± 0.034 | 0.514 · 0.591 | 0.480 · 0.632 | 0.500 · 0.688 | 0.522 · 0.254 | 0.602 · 0.545 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.588 ± 0.035 | 0.449 ± 0.053 | 0.553 · 0.647 | 0.543 · 0.531 | 0.657 · 0.484 | 0.529 · 0.457 | 0.528 · 0.257 |
| **small ResNet, mean pool** | 0.564 ± 0.045 | 0.461 ± 0.038 | 0.533 · 0.629 | 0.530 · 0.523 | 0.623 · 0.535 | 0.533 · 0.526 | 0.525 · 0.233 |
