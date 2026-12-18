# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_small_resnet`.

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
| **small ResNet, attention pool** | 0.501 ± 0.057 | 0.467 ± 0.040 | 0.500 · 0.540 | 0.504 · 0.546 | 0.500 · 0.448 | 0.460 · 0.305 | 0.500 · 0.499 |
| **small ResNet, mean pool** | 0.512 ± 0.071 | 0.465 ± 0.043 | 0.501 · 0.577 | 0.462 · 0.549 | 0.514 · 0.525 | 0.472 · 0.287 | 0.483 · 0.436 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.532 ± 0.009 | 0.594 ± 0.037 | 0.610 · 0.784 | 0.498 · 0.652 | 0.424 · 0.496 | 0.556 · 0.680 | 0.520 · 0.496 |
| **small ResNet, mean pool** | 0.528 ± 0.009 | 0.599 ± 0.023 | 0.594 · 0.795 | 0.500 · 0.643 | 0.419 · 0.496 | 0.600 · 0.743 | 0.487 · 0.441 |
