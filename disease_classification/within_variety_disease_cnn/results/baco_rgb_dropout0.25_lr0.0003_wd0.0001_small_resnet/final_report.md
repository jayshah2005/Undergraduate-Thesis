# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.494 ± 0.035 | 0.412 ± 0.029 | 0.403 · 0.497 | 0.509 · 0.578 | 0.514 · 0.430 | 0.490 · 0.281 | 0.500 · 0.415 |
| **small ResNet, mean pool** | 0.520 ± 0.033 | 0.454 ± 0.040 | 0.477 · 0.597 | 0.510 · 0.553 | 0.533 · 0.495 | 0.455 · 0.234 | 0.519 · 0.443 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.544 ± 0.020 | 0.604 ± 0.038 | 0.607 · 0.753 | 0.476 · 0.620 | 0.405 · 0.494 | 0.596 · 0.748 | 0.546 · 0.521 |
| **small ResNet, mean pool** | 0.529 ± 0.011 | 0.602 ± 0.025 | 0.558 · 0.748 | 0.486 · 0.610 | 0.420 · 0.497 | 0.596 · 0.692 | 0.516 · 0.493 |
