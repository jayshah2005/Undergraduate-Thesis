# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.569 [0.537, 0.602] | 0.511 [0.471, 0.569] | 0.500 · 0.638 | 0.436 · 0.533 | 0.500 · 0.505 | 0.500 · 0.199 | 0.504 · 0.579 |
| **small ResNet + CBAM, mean pool** | 0.567 [0.529, 0.605] | 0.526 [0.486, 0.589] | 0.524 · 0.667 | 0.563 · 0.663 | 0.525 · 0.563 | 0.450 · 0.180 | 0.500 · 0.540 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.516 [0.476, 0.560] | 0.537 [0.502, 0.592] | 0.514 · 0.633 | 0.500 · 0.622 | 0.441 · 0.514 | 0.500 · 0.558 | 0.567 · 0.475 |
| **small ResNet + CBAM, mean pool** | 0.517 [0.475, 0.562] | 0.556 [0.516, 0.615] | 0.545 · 0.747 | 0.500 · 0.598 | 0.505 · 0.531 | 0.500 · 0.685 | 0.564 · 0.512 |
