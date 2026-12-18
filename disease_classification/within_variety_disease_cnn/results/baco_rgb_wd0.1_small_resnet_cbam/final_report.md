# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.480 ± 0.035 | 0.460 ± 0.050 | 0.480 · 0.611 | 0.500 · 0.562 | 0.511 · 0.465 | 0.422 · 0.221 | 0.530 · 0.477 |
| **small ResNet + CBAM, mean pool** | 0.496 ± 0.018 | 0.440 ± 0.032 | 0.493 · 0.603 | 0.500 · 0.582 | 0.494 · 0.378 | 0.488 · 0.241 | 0.484 · 0.411 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.514 ± 0.015 | 0.591 ± 0.020 | 0.586 · 0.771 | 0.495 · 0.660 | 0.410 · 0.504 | 0.544 · 0.650 | 0.480 · 0.465 |
| **small ResNet + CBAM, mean pool** | 0.513 ± 0.022 | 0.593 ± 0.015 | 0.589 · 0.782 | 0.499 · 0.634 | 0.417 · 0.531 | 0.500 · 0.561 | 0.478 · 0.499 |
