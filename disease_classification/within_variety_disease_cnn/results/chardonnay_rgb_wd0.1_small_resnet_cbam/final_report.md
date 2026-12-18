# Disease CNN: small ResNet + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.545 ± 0.033 | 0.539 ± 0.028 | 0.447 · 0.589 | 0.468 · 0.663 | 0.492 · 0.671 | 0.500 · 0.267 | 0.528 · 0.503 |
| **small ResNet + CBAM, mean pool** | 0.549 ± 0.035 | 0.557 ± 0.027 | 0.449 · 0.565 | 0.510 · 0.683 | 0.502 · 0.675 | 0.508 · 0.274 | 0.560 · 0.512 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + CBAM, attention pool** | 0.592 ± 0.023 | 0.493 ± 0.025 | 0.532 · 0.691 | 0.530 · 0.517 | 0.785 · 0.745 | 0.526 · 0.495 | 0.578 · 0.267 |
| **small ResNet + CBAM, mean pool** | 0.566 ± 0.023 | 0.482 ± 0.040 | 0.532 · 0.687 | 0.535 · 0.530 | 0.760 · 0.739 | 0.520 · 0.480 | 0.525 · 0.259 |
