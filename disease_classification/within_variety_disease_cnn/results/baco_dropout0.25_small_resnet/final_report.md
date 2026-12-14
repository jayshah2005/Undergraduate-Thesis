# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_small_resnet`.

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
| **small ResNet, attention pool** | 0.591 [0.566, 0.613] | 0.510 [0.476, 0.569] | 0.500 · 0.656 | 0.498 · 0.534 | 0.500 · 0.639 | 0.500 · 0.236 | 0.500 · 0.530 |
| **small ResNet, mean pool** | 0.570 [0.538, 0.603] | 0.456 [0.437, 0.495] | 0.500 · 0.679 | 0.508 · 0.532 | 0.500 · 0.587 | 0.500 · 0.207 | 0.470 · 0.355 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.525 [0.483, 0.567] | 0.544 [0.509, 0.603] | 0.512 · 0.689 | 0.565 · 0.602 | 0.493 · 0.548 | 0.500 · 0.694 | 0.417 · 0.431 |
| **small ResNet, mean pool** | 0.476 [0.426, 0.527] | 0.522 [0.486, 0.581] | 0.649 · 0.677 | 0.500 · 0.665 | 0.418 · 0.499 | 0.480 · 0.684 | 0.388 · 0.463 |
