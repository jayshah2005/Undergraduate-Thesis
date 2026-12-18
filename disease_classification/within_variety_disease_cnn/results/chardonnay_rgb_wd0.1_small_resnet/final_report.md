# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet, attention pool** | 0.539 ± 0.034 | 0.546 ± 0.038 | 0.481 · 0.569 | 0.474 · 0.681 | 0.503 · 0.676 | 0.520 · 0.317 | 0.522 · 0.487 |
| **small ResNet, mean pool** | 0.568 ± 0.021 | 0.544 ± 0.052 | 0.547 · 0.534 | 0.515 · 0.686 | 0.500 · 0.682 | 0.485 · 0.233 | 0.595 · 0.539 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.583 ± 0.021 | 0.485 ± 0.014 | 0.518 · 0.682 | 0.530 · 0.516 | 0.707 · 0.673 | 0.512 · 0.451 | 0.545 · 0.263 |
| **small ResNet, mean pool** | 0.558 ± 0.045 | 0.457 ± 0.031 | 0.547 · 0.658 | 0.522 · 0.523 | 0.686 · 0.750 | 0.509 · 0.492 | 0.528 · 0.251 |
