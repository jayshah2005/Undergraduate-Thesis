# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet, attention pool** | 0.560 [0.542, 0.577] | 0.465 [0.444, 0.502] | 0.500 · 0.605 | 0.490 · 0.567 | 0.500 · 0.463 | 0.500 · 0.198 | 0.500 · 0.459 |
| **small ResNet, mean pool** | 0.528 [0.497, 0.557] | 0.485 [0.448, 0.544] | 0.500 · 0.671 | 0.475 · 0.532 | 0.500 · 0.334 | 0.500 · 0.249 | 0.463 · 0.506 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.517 [0.472, 0.565] | 0.566 [0.526, 0.618] | 0.484 · 0.712 | 0.596 · 0.605 | 0.444 · 0.502 | 0.580 · 0.648 | 0.389 · 0.523 |
| **small ResNet, mean pool** | 0.505 [0.467, 0.541] | 0.525 [0.494, 0.578] | 0.500 · 0.662 | 0.490 · 0.608 | 0.521 · 0.561 | 0.520 · 0.664 | 0.386 · 0.420 |
