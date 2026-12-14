# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.544 [0.522, 0.567] | 0.465 [0.446, 0.510] | 0.524 · 0.651 | 0.500 · 0.531 | 0.482 · 0.397 | 0.525 · 0.221 | 0.500 · 0.480 |
| **small ResNet + CBAM, mean pool** | 0.570 [0.527, 0.611] | 0.517 [0.470, 0.580] | 0.524 · 0.668 | 0.539 · 0.535 | 0.525 · 0.571 | 0.425 · 0.186 | 0.569 · 0.545 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.507 [0.461, 0.553] | 0.544 [0.505, 0.607] | 0.582 · 0.681 | 0.500 · 0.629 | 0.476 · 0.507 | 0.500 · 0.706 | 0.420 · 0.462 |
| **small ResNet + CBAM, mean pool** | 0.490 [0.450, 0.530] | 0.534 [0.502, 0.580] | 0.568 · 0.706 | 0.500 · 0.639 | 0.483 · 0.530 | 0.500 · 0.495 | 0.433 · 0.490 |
