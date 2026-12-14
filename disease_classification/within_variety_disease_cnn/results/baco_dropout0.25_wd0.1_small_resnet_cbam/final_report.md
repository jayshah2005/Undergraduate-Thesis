# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + CBAM, attention pool** | 0.560 [0.525, 0.597] | 0.503 [0.464, 0.561] | 0.500 · 0.675 | 0.542 · 0.593 | 0.500 · 0.338 | 0.475 · 0.176 | 0.500 · 0.469 |
| **small ResNet + CBAM, mean pool** | 0.566 [0.535, 0.599] | 0.495 [0.464, 0.548] | 0.500 · 0.665 | 0.477 · 0.568 | 0.500 · 0.490 | 0.500 · 0.209 | 0.500 · 0.441 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.515 [0.472, 0.562] | 0.544 [0.504, 0.603] | 0.554 · 0.640 | 0.500 · 0.609 | 0.469 · 0.508 | 0.500 · 0.685 | 0.489 · 0.494 |
| **small ResNet + CBAM, mean pool** | 0.481 [0.435, 0.531] | 0.518 [0.482, 0.577] | 0.587 · 0.656 | 0.500 · 0.624 | 0.385 · 0.491 | 0.500 · 0.638 | 0.396 · 0.421 |
