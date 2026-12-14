# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.589 [0.561, 0.618] | 0.499 [0.473, 0.546] | 0.500 · 0.603 | 0.567 · 0.607 | 0.500 · 0.447 | 0.500 · 0.192 | 0.500 · 0.542 |
| **small ResNet + ECA, mean pool** | 0.604 [0.574, 0.634] | 0.531 [0.486, 0.589] | 0.500 · 0.670 | 0.644 · 0.655 | 0.500 · 0.607 | 0.525 · 0.226 | 0.500 · 0.588 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.517 [0.480, 0.554] | 0.574 [0.536, 0.634] | 0.493 · 0.683 | 0.448 · 0.623 | 0.519 · 0.591 | 0.580 · 0.706 | 0.476 · 0.463 |
| **small ResNet + ECA, mean pool** | 0.541 [0.489, 0.590] | 0.564 [0.520, 0.631] | 0.533 · 0.670 | 0.532 · 0.587 | 0.448 · 0.512 | 0.600 · 0.679 | 0.471 · 0.459 |
