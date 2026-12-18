# Disease CNN: small ResNet + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_wd0.0001_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet + CBAM, attention pool** | 0.545 ± 0.020 | 0.537 ± 0.018 | 0.491 · 0.607 | 0.475 · 0.651 | 0.478 · 0.653 | 0.533 · 0.261 | 0.521 · 0.477 |
| **small ResNet + CBAM, mean pool** | 0.532 ± 0.007 | 0.561 ± 0.016 | 0.489 · 0.616 | 0.516 · 0.688 | 0.504 · 0.680 | 0.528 · 0.278 | 0.496 · 0.493 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + CBAM, attention pool** | 0.558 ± 0.024 | 0.465 ± 0.033 | 0.526 · 0.691 | 0.520 · 0.527 | 0.753 · 0.735 | 0.505 · 0.468 | 0.550 · 0.264 |
| **small ResNet + CBAM, mean pool** | 0.557 ± 0.062 | 0.474 ± 0.043 | 0.518 · 0.693 | 0.512 · 0.525 | 0.743 · 0.764 | 0.515 · 0.477 | 0.508 · 0.250 |
