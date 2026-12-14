# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.560 [0.539, 0.581] | 0.471 [0.444, 0.515] | 0.500 · 0.656 | 0.469 · 0.530 | 0.500 · 0.348 | 0.500 · 0.190 | 0.517 · 0.313 |
| **small ResNet, mean pool** | 0.559 [0.540, 0.579] | 0.515 [0.484, 0.556] | 0.548 · 0.685 | 0.450 · 0.501 | 0.500 · 0.493 | 0.500 · 0.207 | 0.500 · 0.649 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.571 [0.529, 0.615] | 0.565 [0.525, 0.631] | 0.589 · 0.657 | 0.601 · 0.606 | 0.512 · 0.515 | 0.560 · 0.678 | 0.468 · 0.441 |
| **small ResNet, mean pool** | 0.539 [0.493, 0.586] | 0.566 [0.527, 0.628] | 0.524 · 0.743 | 0.565 · 0.626 | 0.516 · 0.542 | 0.620 · 0.660 | 0.385 · 0.443 |
