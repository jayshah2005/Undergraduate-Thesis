# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet, attention pool** | 0.562 [0.523, 0.598] | 0.555 [0.515, 0.608] | 0.516 · 0.602 | 0.500 · 0.722 | 0.471 · 0.655 | 0.450 · 0.263 | 0.587 · 0.484 |
| **small ResNet, mean pool** | 0.570 [0.533, 0.606] | 0.568 [0.523, 0.625] | 0.489 · 0.603 | 0.500 · 0.742 | 0.500 · 0.690 | 0.500 · 0.252 | 0.596 · 0.544 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.596 [0.542, 0.648] | 0.485 [0.415, 0.569] | 0.554 · 0.692 | 0.508 · 0.525 | 0.729 · 0.701 | 0.553 · 0.533 | 0.550 · 0.257 |
| **small ResNet, mean pool** | 0.589 [0.537, 0.643] | 0.478 [0.411, 0.559] | 0.535 · 0.675 | 0.542 · 0.529 | 0.752 · 0.765 | 0.500 · 0.569 | 0.537 · 0.252 |
