# Disease CNN: small ResNet + ECA, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.568 ± 0.026 | 0.493 ± 0.055 | 0.515 · 0.602 | 0.481 · 0.557 | 0.516 · 0.497 | 0.500 · 0.229 | 0.496 · 0.456 |
| **small ResNet + ECA, mean pool** | 0.545 ± 0.047 | 0.481 ± 0.029 | 0.500 · 0.638 | 0.507 · 0.599 | 0.514 · 0.374 | 0.465 · 0.221 | 0.500 · 0.433 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.524 ± 0.015 | 0.567 ± 0.035 | 0.517 · 0.758 | 0.515 · 0.626 | 0.426 · 0.516 | 0.556 · 0.706 | 0.502 · 0.468 |
| **small ResNet + ECA, mean pool** | 0.531 ± 0.016 | 0.598 ± 0.029 | 0.573 · 0.774 | 0.489 · 0.646 | 0.455 · 0.502 | 0.572 · 0.716 | 0.490 · 0.472 |
