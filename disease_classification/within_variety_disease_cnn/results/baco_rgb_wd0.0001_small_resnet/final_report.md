# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.552 ± 0.047 | 0.490 ± 0.024 | 0.500 · 0.517 | 0.494 · 0.577 | 0.504 · 0.529 | 0.435 · 0.295 | 0.514 · 0.445 |
| **small ResNet, mean pool** | 0.506 ± 0.056 | 0.454 ± 0.020 | 0.487 · 0.534 | 0.458 · 0.545 | 0.467 · 0.409 | 0.468 · 0.259 | 0.520 · 0.467 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.538 ± 0.032 | 0.598 ± 0.044 | 0.585 · 0.782 | 0.523 · 0.635 | 0.437 · 0.496 | 0.608 · 0.722 | 0.463 · 0.477 |
| **small ResNet, mean pool** | 0.535 ± 0.007 | 0.600 ± 0.029 | 0.593 · 0.794 | 0.510 · 0.617 | 0.441 · 0.499 | 0.604 · 0.732 | 0.469 · 0.452 |
