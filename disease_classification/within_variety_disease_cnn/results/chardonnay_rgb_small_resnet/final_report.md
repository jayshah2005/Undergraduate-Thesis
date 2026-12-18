# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet`.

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
| **small ResNet, attention pool** | 0.543 ± 0.036 | 0.547 ± 0.047 | 0.481 · 0.599 | 0.519 · 0.700 | 0.486 · 0.685 | 0.508 · 0.308 | 0.536 · 0.498 |
| **small ResNet, mean pool** | 0.562 ± 0.021 | 0.552 ± 0.062 | 0.540 · 0.549 | 0.501 · 0.684 | 0.494 · 0.683 | 0.488 · 0.230 | 0.566 · 0.533 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.589 ± 0.023 | 0.491 ± 0.025 | 0.535 · 0.686 | 0.530 · 0.525 | 0.736 · 0.677 | 0.507 · 0.451 | 0.545 · 0.266 |
| **small ResNet, mean pool** | 0.567 ± 0.031 | 0.463 ± 0.025 | 0.532 · 0.661 | 0.522 · 0.523 | 0.707 · 0.784 | 0.505 · 0.481 | 0.560 · 0.260 |
