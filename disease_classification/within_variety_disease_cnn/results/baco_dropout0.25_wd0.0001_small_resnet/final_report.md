# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.562 [0.535, 0.589] | 0.483 [0.461, 0.531] | 0.500 · 0.596 | 0.431 · 0.520 | 0.500 · 0.559 | 0.500 · 0.263 | 0.517 · 0.508 |
| **small ResNet, mean pool** | 0.576 [0.551, 0.603] | 0.501 [0.466, 0.560] | 0.500 · 0.663 | 0.539 · 0.583 | 0.500 · 0.473 | 0.500 · 0.266 | 0.500 · 0.371 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.484 [0.444, 0.527] | 0.525 [0.492, 0.583] | 0.509 · 0.693 | 0.500 · 0.539 | 0.404 · 0.484 | 0.500 · 0.716 | 0.401 · 0.439 |
| **small ResNet, mean pool** | 0.513 [0.474, 0.552] | 0.544 [0.511, 0.593] | 0.484 · 0.764 | 0.500 · 0.641 | 0.488 · 0.496 | 0.580 · 0.717 | 0.500 · 0.451 |
