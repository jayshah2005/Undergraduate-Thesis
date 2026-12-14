# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.593 [0.572, 0.614] | 0.500 [0.473, 0.540] | 0.500 · 0.627 | 0.491 · 0.635 | 0.500 · 0.591 | 0.500 · 0.264 | 0.500 · 0.549 |
| **small ResNet + ECA, mean pool** | 0.575 [0.546, 0.604] | 0.520 [0.483, 0.576] | 0.500 · 0.636 | 0.494 · 0.657 | 0.500 · 0.538 | 0.475 · 0.185 | 0.500 · 0.529 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.514 [0.480, 0.547] | 0.561 [0.530, 0.615] | 0.505 · 0.680 | 0.534 · 0.603 | 0.493 · 0.541 | 0.500 · 0.723 | 0.500 · 0.468 |
| **small ResNet + ECA, mean pool** | 0.554 [0.505, 0.603] | 0.551 [0.512, 0.615] | 0.509 · 0.710 | 0.580 · 0.610 | 0.481 · 0.506 | 0.660 · 0.693 | 0.466 · 0.455 |
