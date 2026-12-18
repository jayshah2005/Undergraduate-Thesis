# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.550 ± 0.025 | 0.554 ± 0.032 | 0.489 · 0.598 | 0.514 · 0.708 | 0.501 · 0.682 | 0.528 · 0.262 | 0.543 · 0.520 |
| **small ResNet, mean pool** | 0.564 ± 0.011 | 0.557 ± 0.009 | 0.526 · 0.591 | 0.500 · 0.635 | 0.513 · 0.704 | 0.522 · 0.282 | 0.523 · 0.535 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.589 ± 0.024 | 0.472 ± 0.029 | 0.519 · 0.633 | 0.558 · 0.519 | 0.740 · 0.650 | 0.531 · 0.503 | 0.560 · 0.275 |
| **small ResNet, mean pool** | 0.593 ± 0.025 | 0.482 ± 0.046 | 0.518 · 0.662 | 0.532 · 0.535 | 0.762 · 0.663 | 0.507 · 0.476 | 0.530 · 0.265 |
