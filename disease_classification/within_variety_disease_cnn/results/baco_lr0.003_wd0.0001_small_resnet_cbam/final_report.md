# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.574 [0.545, 0.604] | 0.505 [0.477, 0.547] | 0.500 · 0.654 | 0.492 · 0.580 | 0.500 · 0.474 | 0.475 · 0.190 | 0.500 · 0.621 |
| **small ResNet + CBAM, mean pool** | 0.577 [0.556, 0.600] | 0.508 [0.480, 0.557] | 0.500 · 0.660 | 0.568 · 0.657 | 0.500 · 0.562 | 0.500 · 0.222 | 0.500 · 0.579 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.545 [0.504, 0.584] | 0.562 [0.524, 0.622] | 0.582 · 0.634 | 0.446 · 0.613 | 0.554 · 0.553 | 0.500 · 0.676 | 0.532 · 0.456 |
| **small ResNet + CBAM, mean pool** | 0.487 [0.442, 0.534] | 0.557 [0.522, 0.616] | 0.438 · 0.677 | 0.513 · 0.605 | 0.421 · 0.543 | 0.560 · 0.670 | 0.383 · 0.426 |
