# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.0003_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.579 ± 0.026 | 0.573 ± 0.026 | 0.565 · 0.639 | 0.534 · 0.688 | 0.527 · 0.686 | 0.515 · 0.300 | 0.505 · 0.519 |
| **small ResNet, mean pool** | 0.567 ± 0.013 | 0.582 ± 0.012 | 0.539 · 0.640 | 0.489 · 0.653 | 0.512 · 0.680 | 0.488 · 0.251 | 0.542 · 0.536 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.549 ± 0.026 | 0.454 ± 0.030 | 0.546 · 0.650 | 0.518 · 0.523 | 0.596 · 0.545 | 0.520 · 0.476 | 0.573 · 0.255 |
| **small ResNet, mean pool** | 0.557 ± 0.048 | 0.462 ± 0.055 | 0.515 · 0.683 | 0.515 · 0.536 | 0.626 · 0.547 | 0.526 · 0.537 | 0.573 · 0.236 |
