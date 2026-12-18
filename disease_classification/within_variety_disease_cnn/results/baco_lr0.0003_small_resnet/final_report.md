# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet, attention pool** | 0.543 ± 0.051 | 0.482 ± 0.028 | 0.556 · 0.619 | 0.493 · 0.562 | 0.506 · 0.496 | 0.497 · 0.201 | 0.482 · 0.442 |
| **small ResNet, mean pool** | 0.504 ± 0.093 | 0.468 ± 0.043 | 0.522 · 0.703 | 0.496 · 0.578 | 0.482 · 0.426 | 0.458 · 0.214 | 0.500 · 0.531 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.516 ± 0.020 | 0.563 ± 0.022 | 0.561 · 0.746 | 0.487 · 0.609 | 0.486 · 0.560 | 0.532 · 0.590 | 0.459 · 0.470 |
| **small ResNet, mean pool** | 0.510 ± 0.016 | 0.552 ± 0.036 | 0.498 · 0.724 | 0.499 · 0.580 | 0.479 · 0.537 | 0.516 · 0.583 | 0.452 · 0.477 |
