# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + ECA, attention pool** | 0.592 [0.563, 0.622] | 0.503 [0.466, 0.553] | 0.500 · 0.563 | 0.592 · 0.557 | 0.525 · 0.512 | 0.487 · 0.239 | 0.500 · 0.547 |
| **small ResNet + ECA, mean pool** | 0.554 [0.542, 0.567] | 0.486 [0.456, 0.541] | 0.500 · 0.641 | 0.500 · 0.602 | 0.500 · 0.545 | 0.525 · 0.235 | 0.500 · 0.485 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.478 [0.428, 0.527] | 0.582 [0.538, 0.637] | 0.470 · 0.715 | 0.422 · 0.580 | 0.448 · 0.477 | 0.500 · 0.701 | 0.436 · 0.526 |
| **small ResNet + ECA, mean pool** | 0.504 [0.460, 0.550] | 0.538 [0.507, 0.585] | 0.587 · 0.711 | 0.446 · 0.579 | 0.448 · 0.503 | 0.580 · 0.687 | 0.476 · 0.487 |
