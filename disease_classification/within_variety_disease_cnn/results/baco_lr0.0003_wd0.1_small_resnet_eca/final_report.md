# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.564 [0.528, 0.602] | 0.466 [0.442, 0.510] | 0.520 · 0.599 | 0.605 · 0.697 | 0.525 · 0.544 | 0.450 · 0.177 | 0.500 · 0.472 |
| **small ResNet + ECA, mean pool** | 0.580 [0.542, 0.616] | 0.498 [0.467, 0.543] | 0.571 · 0.694 | 0.563 · 0.665 | 0.500 · 0.491 | 0.488 · 0.214 | 0.500 · 0.598 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.488 [0.454, 0.523] | 0.534 [0.501, 0.583] | 0.453 · 0.676 | 0.500 · 0.584 | 0.420 · 0.517 | 0.500 · 0.700 | 0.494 · 0.510 |
| **small ResNet + ECA, mean pool** | 0.507 [0.464, 0.553] | 0.542 [0.507, 0.596] | 0.535 · 0.675 | 0.500 · 0.642 | 0.517 · 0.508 | 0.500 · 0.679 | 0.470 · 0.496 |
