# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet`.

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
| **small ResNet, attention pool** | 0.568 [0.550, 0.588] | 0.488 [0.465, 0.537] | 0.500 · 0.644 | 0.531 · 0.586 | 0.500 · 0.384 | 0.500 · 0.200 | 0.500 · 0.477 |
| **small ResNet, mean pool** | 0.553 [0.517, 0.587] | 0.512 [0.475, 0.553] | 0.485 · 0.667 | 0.456 · 0.507 | 0.525 · 0.550 | 0.500 · 0.209 | 0.500 · 0.633 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.547 [0.499, 0.595] | 0.581 [0.536, 0.648] | 0.509 · 0.680 | 0.583 · 0.613 | 0.486 · 0.558 | 0.580 · 0.657 | 0.455 · 0.466 |
| **small ResNet, mean pool** | 0.515 [0.463, 0.568] | 0.546 [0.512, 0.598] | 0.561 · 0.676 | 0.545 · 0.666 | 0.441 · 0.548 | 0.560 · 0.682 | 0.454 · 0.438 |
