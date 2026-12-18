# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.565 ± 0.031 | 0.498 ± 0.025 | 0.523 · 0.581 | 0.504 · 0.581 | 0.507 · 0.510 | 0.517 · 0.281 | 0.511 · 0.533 |
| **small ResNet + ECA, mean pool** | 0.536 ± 0.041 | 0.482 ± 0.037 | 0.519 · 0.604 | 0.485 · 0.569 | 0.505 · 0.519 | 0.543 · 0.267 | 0.523 · 0.486 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.524 ± 0.017 | 0.580 ± 0.017 | 0.528 · 0.707 | 0.494 · 0.628 | 0.490 · 0.538 | 0.540 · 0.662 | 0.470 · 0.507 |
| **small ResNet + ECA, mean pool** | 0.508 ± 0.026 | 0.545 ± 0.007 | 0.525 · 0.729 | 0.500 · 0.615 | 0.476 · 0.522 | 0.536 · 0.638 | 0.489 · 0.487 |
