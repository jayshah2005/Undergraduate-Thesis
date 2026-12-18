# Disease CNN: small ResNet + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.0003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet + ECA, attention pool** | 0.568 ± 0.026 | 0.574 ± 0.040 | 0.508 · 0.601 | 0.534 · 0.664 | 0.502 · 0.689 | 0.502 · 0.273 | 0.557 · 0.530 |
| **small ResNet + ECA, mean pool** | 0.553 ± 0.028 | 0.570 ± 0.032 | 0.504 · 0.644 | 0.493 · 0.692 | 0.507 · 0.689 | 0.500 · 0.298 | 0.569 · 0.550 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + ECA, attention pool** | 0.581 ± 0.013 | 0.473 ± 0.033 | 0.569 · 0.678 | 0.543 · 0.537 | 0.664 · 0.639 | 0.519 · 0.508 | 0.517 · 0.248 |
| **small ResNet + ECA, mean pool** | 0.572 ± 0.038 | 0.484 ± 0.031 | 0.543 · 0.669 | 0.545 · 0.531 | 0.658 · 0.680 | 0.518 · 0.486 | 0.570 · 0.252 |
