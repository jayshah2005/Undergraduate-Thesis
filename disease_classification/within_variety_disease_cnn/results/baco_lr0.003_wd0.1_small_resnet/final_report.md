# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet`.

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
| **small ResNet, attention pool** | 0.531 ± 0.057 | 0.483 ± 0.026 | 0.520 · 0.634 | 0.509 · 0.580 | 0.500 · 0.449 | 0.500 · 0.214 | 0.487 · 0.510 |
| **small ResNet, mean pool** | 0.557 ± 0.032 | 0.496 ± 0.014 | 0.539 · 0.635 | 0.488 · 0.555 | 0.526 · 0.467 | 0.495 · 0.250 | 0.490 · 0.511 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.518 ± 0.035 | 0.573 ± 0.015 | 0.537 · 0.692 | 0.516 · 0.629 | 0.477 · 0.560 | 0.524 · 0.641 | 0.446 · 0.460 |
| **small ResNet, mean pool** | 0.505 ± 0.037 | 0.555 ± 0.032 | 0.499 · 0.697 | 0.508 · 0.608 | 0.490 · 0.559 | 0.544 · 0.648 | 0.468 · 0.476 |
