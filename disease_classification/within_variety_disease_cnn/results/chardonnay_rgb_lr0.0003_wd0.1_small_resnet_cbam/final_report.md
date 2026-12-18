# Disease CNN: small ResNet + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.550 ± 0.023 | 0.534 ± 0.020 | 0.500 · 0.599 | 0.472 · 0.650 | 0.487 · 0.644 | 0.505 · 0.263 | 0.525 · 0.475 |
| **small ResNet + CBAM, mean pool** | 0.530 ± 0.013 | 0.561 ± 0.016 | 0.455 · 0.621 | 0.513 · 0.695 | 0.513 · 0.681 | 0.537 · 0.293 | 0.499 · 0.497 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + CBAM, attention pool** | 0.567 ± 0.019 | 0.472 ± 0.035 | 0.518 · 0.692 | 0.540 · 0.533 | 0.784 · 0.726 | 0.511 · 0.473 | 0.547 · 0.265 |
| **small ResNet + CBAM, mean pool** | 0.539 ± 0.047 | 0.460 ± 0.053 | 0.520 · 0.695 | 0.505 · 0.524 | 0.668 · 0.652 | 0.524 · 0.473 | 0.510 · 0.256 |
