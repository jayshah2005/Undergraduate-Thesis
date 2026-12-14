# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.559 [0.542, 0.575] | 0.489 [0.463, 0.536] | 0.500 · 0.543 | 0.494 · 0.547 | 0.500 · 0.630 | 0.500 · 0.242 | 0.500 · 0.528 |
| **small ResNet + ECA, mean pool** | 0.525 [0.492, 0.558] | 0.481 [0.457, 0.527] | 0.500 · 0.691 | 0.440 · 0.611 | 0.500 · 0.474 | 0.463 · 0.253 | 0.500 · 0.567 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.476 [0.426, 0.526] | 0.547 [0.507, 0.612] | 0.517 · 0.721 | 0.458 · 0.643 | 0.430 · 0.522 | 0.500 · 0.712 | 0.357 · 0.431 |
| **small ResNet + ECA, mean pool** | 0.495 [0.444, 0.549] | 0.538 [0.499, 0.603] | 0.486 · 0.705 | 0.528 · 0.652 | 0.537 · 0.503 | 0.500 · 0.703 | 0.343 · 0.444 |
