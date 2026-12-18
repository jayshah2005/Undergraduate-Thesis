# Disease CNN: small ResNet + ECA, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.564 ± 0.026 | 0.487 ± 0.060 | 0.509 · 0.603 | 0.481 · 0.557 | 0.510 · 0.484 | 0.500 · 0.229 | 0.501 · 0.465 |
| **small ResNet + ECA, mean pool** | 0.551 ± 0.037 | 0.483 ± 0.034 | 0.500 · 0.635 | 0.494 · 0.572 | 0.485 · 0.360 | 0.455 · 0.216 | 0.500 · 0.432 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.529 ± 0.018 | 0.568 ± 0.023 | 0.517 · 0.776 | 0.506 · 0.625 | 0.422 · 0.520 | 0.556 · 0.711 | 0.527 · 0.478 |
| **small ResNet + ECA, mean pool** | 0.527 ± 0.013 | 0.600 ± 0.017 | 0.575 · 0.786 | 0.507 · 0.644 | 0.411 · 0.492 | 0.588 · 0.719 | 0.485 · 0.467 |
