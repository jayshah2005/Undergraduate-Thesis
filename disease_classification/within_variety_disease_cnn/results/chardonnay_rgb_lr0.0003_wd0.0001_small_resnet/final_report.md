# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.561 ± 0.025 | 0.555 ± 0.031 | 0.493 · 0.583 | 0.490 · 0.630 | 0.507 · 0.666 | 0.517 · 0.289 | 0.551 · 0.517 |
| **small ResNet, mean pool** | 0.552 ± 0.012 | 0.535 ± 0.019 | 0.520 · 0.596 | 0.484 · 0.625 | 0.500 · 0.682 | 0.542 · 0.275 | 0.591 · 0.528 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.576 ± 0.045 | 0.438 ± 0.060 | 0.541 · 0.634 | 0.542 · 0.525 | 0.655 · 0.486 | 0.515 · 0.457 | 0.518 · 0.244 |
| **small ResNet, mean pool** | 0.557 ± 0.028 | 0.451 ± 0.019 | 0.525 · 0.629 | 0.537 · 0.518 | 0.581 · 0.456 | 0.528 · 0.527 | 0.537 · 0.247 |
