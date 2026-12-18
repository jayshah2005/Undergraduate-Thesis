# Disease CNN: small ResNet + ECA, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet + ECA, attention pool** | 0.487 ± 0.035 | 0.417 ± 0.031 | 0.436 · 0.510 | 0.493 · 0.563 | 0.540 · 0.414 | 0.510 · 0.288 | 0.487 · 0.419 |
| **small ResNet + ECA, mean pool** | 0.507 ± 0.030 | 0.431 ± 0.026 | 0.452 · 0.544 | 0.480 · 0.573 | 0.469 · 0.307 | 0.535 · 0.351 | 0.484 · 0.425 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.532 ± 0.021 | 0.582 ± 0.019 | 0.565 · 0.766 | 0.481 · 0.629 | 0.446 · 0.499 | 0.592 · 0.682 | 0.520 · 0.497 |
| **small ResNet + ECA, mean pool** | 0.533 ± 0.018 | 0.582 ± 0.016 | 0.608 · 0.783 | 0.515 · 0.603 | 0.420 · 0.485 | 0.556 · 0.742 | 0.491 · 0.467 |
