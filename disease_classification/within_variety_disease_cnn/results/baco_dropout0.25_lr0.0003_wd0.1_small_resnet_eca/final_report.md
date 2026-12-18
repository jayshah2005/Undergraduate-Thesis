# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + ECA, attention pool** | 0.508 ± 0.040 | 0.476 ± 0.028 | 0.497 · 0.638 | 0.477 · 0.544 | 0.516 · 0.493 | 0.505 · 0.230 | 0.514 · 0.548 |
| **small ResNet + ECA, mean pool** | 0.506 ± 0.051 | 0.481 ± 0.031 | 0.502 · 0.585 | 0.521 · 0.578 | 0.521 · 0.549 | 0.463 · 0.203 | 0.497 · 0.499 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.496 ± 0.017 | 0.529 ± 0.006 | 0.525 · 0.685 | 0.500 · 0.572 | 0.476 · 0.534 | 0.508 · 0.635 | 0.431 · 0.457 |
| **small ResNet + ECA, mean pool** | 0.506 ± 0.007 | 0.538 ± 0.010 | 0.543 · 0.737 | 0.488 · 0.619 | 0.461 · 0.513 | 0.512 · 0.612 | 0.481 · 0.485 |
