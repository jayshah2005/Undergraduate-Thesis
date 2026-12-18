# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet, attention pool** | 0.510 ± 0.043 | 0.473 ± 0.014 | 0.482 · 0.545 | 0.466 · 0.539 | 0.476 · 0.393 | 0.432 · 0.196 | 0.510 · 0.471 |
| **small ResNet, mean pool** | 0.544 ± 0.034 | 0.466 ± 0.021 | 0.494 · 0.537 | 0.481 · 0.558 | 0.534 · 0.490 | 0.483 · 0.254 | 0.478 · 0.445 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.522 ± 0.015 | 0.584 ± 0.028 | 0.529 · 0.764 | 0.509 · 0.614 | 0.430 · 0.508 | 0.576 · 0.708 | 0.462 · 0.453 |
| **small ResNet, mean pool** | 0.546 ± 0.014 | 0.626 ± 0.008 | 0.615 · 0.792 | 0.524 · 0.646 | 0.439 · 0.512 | 0.640 · 0.758 | 0.455 · 0.435 |
