# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.482 ± 0.046 | 0.441 ± 0.036 | 0.457 · 0.582 | 0.489 · 0.572 | 0.508 · 0.450 | 0.477 · 0.206 | 0.540 · 0.507 |
| **small ResNet + CBAM, mean pool** | 0.488 ± 0.026 | 0.435 ± 0.020 | 0.449 · 0.584 | 0.481 · 0.571 | 0.471 · 0.329 | 0.508 · 0.192 | 0.528 · 0.479 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.511 ± 0.018 | 0.562 ± 0.023 | 0.530 · 0.754 | 0.506 · 0.609 | 0.415 · 0.497 | 0.528 · 0.555 | 0.478 · 0.458 |
| **small ResNet + CBAM, mean pool** | 0.506 ± 0.018 | 0.582 ± 0.033 | 0.578 · 0.784 | 0.510 · 0.621 | 0.401 · 0.511 | 0.540 · 0.623 | 0.434 · 0.437 |
