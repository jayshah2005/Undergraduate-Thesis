# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + CBAM, attention pool** | 0.576 [0.545, 0.612] | 0.491 [0.456, 0.555] | 0.524 · 0.598 | 0.482 · 0.531 | 0.500 · 0.467 | 0.525 · 0.224 | 0.500 · 0.494 |
| **small ResNet + CBAM, mean pool** | 0.540 [0.500, 0.581] | 0.546 [0.497, 0.612] | 0.524 · 0.681 | 0.436 · 0.654 | 0.525 · 0.463 | 0.400 · 0.180 | 0.545 · 0.534 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.495 [0.450, 0.540] | 0.553 [0.511, 0.618] | 0.526 · 0.677 | 0.500 · 0.621 | 0.411 · 0.518 | 0.500 · 0.713 | 0.457 · 0.486 |
| **small ResNet + CBAM, mean pool** | 0.495 [0.451, 0.539] | 0.518 [0.485, 0.573] | 0.561 · 0.700 | 0.500 · 0.640 | 0.517 · 0.501 | 0.500 · 0.494 | 0.425 · 0.452 |
