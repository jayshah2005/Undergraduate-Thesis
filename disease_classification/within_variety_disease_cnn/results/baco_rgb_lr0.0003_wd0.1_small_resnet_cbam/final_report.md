# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.500 ± 0.028 | 0.425 ± 0.044 | 0.494 · 0.616 | 0.504 · 0.538 | 0.489 · 0.354 | 0.490 · 0.196 | 0.479 · 0.422 |
| **small ResNet + CBAM, mean pool** | 0.500 ± 0.036 | 0.449 ± 0.043 | 0.501 · 0.641 | 0.495 · 0.547 | 0.465 · 0.384 | 0.435 · 0.303 | 0.508 · 0.451 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.517 ± 0.031 | 0.591 ± 0.028 | 0.603 · 0.794 | 0.524 · 0.640 | 0.405 · 0.515 | 0.524 · 0.562 | 0.488 · 0.479 |
| **small ResNet + CBAM, mean pool** | 0.519 ± 0.033 | 0.598 ± 0.029 | 0.626 · 0.786 | 0.504 · 0.618 | 0.433 · 0.552 | 0.524 · 0.748 | 0.471 · 0.484 |
