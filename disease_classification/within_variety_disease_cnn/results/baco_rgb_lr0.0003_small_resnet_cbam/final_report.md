# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.475 ± 0.051 | 0.420 ± 0.046 | 0.496 · 0.615 | 0.507 · 0.539 | 0.489 · 0.354 | 0.488 · 0.248 | 0.478 · 0.421 |
| **small ResNet + CBAM, mean pool** | 0.485 ± 0.056 | 0.445 ± 0.040 | 0.501 · 0.642 | 0.487 · 0.547 | 0.469 · 0.375 | 0.497 · 0.342 | 0.512 · 0.446 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.523 ± 0.040 | 0.602 ± 0.037 | 0.638 · 0.809 | 0.534 · 0.648 | 0.396 · 0.516 | 0.524 · 0.618 | 0.489 · 0.505 |
| **small ResNet + CBAM, mean pool** | 0.528 ± 0.013 | 0.608 ± 0.019 | 0.598 · 0.784 | 0.499 · 0.617 | 0.433 · 0.553 | 0.528 · 0.749 | 0.499 · 0.497 |
