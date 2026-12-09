# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.570 [0.546, 0.597] | 0.512 [0.471, 0.565] | 0.524 · 0.685 | 0.502 · 0.606 | 0.500 · 0.491 | 0.487 · 0.333 | 0.517 · 0.452 |
| **small ResNet, mean pool** | 0.580 [0.543, 0.621] | 0.498 [0.472, 0.546] | 0.494 · 0.710 | 0.516 · 0.591 | 0.557 · 0.578 | 0.487 · 0.207 | 0.500 · 0.527 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.510 [0.467, 0.558] | 0.532 [0.495, 0.591] | 0.635 · 0.742 | 0.544 · 0.609 | 0.430 · 0.507 | 0.500 · 0.642 | 0.364 · 0.440 |
| **small ResNet, mean pool** | 0.537 [0.491, 0.581] | 0.553 [0.511, 0.619] | 0.500 · 0.749 | 0.500 · 0.554 | 0.563 · 0.521 | 0.580 · 0.694 | 0.421 · 0.465 |
