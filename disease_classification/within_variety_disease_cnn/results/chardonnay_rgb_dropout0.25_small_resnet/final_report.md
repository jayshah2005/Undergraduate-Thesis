# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_small_resnet`.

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
| **small ResNet, attention pool** | 0.551 ± 0.029 | 0.552 ± 0.042 | 0.471 · 0.564 | 0.519 · 0.709 | 0.504 · 0.673 | 0.518 · 0.273 | 0.554 · 0.528 |
| **small ResNet, mean pool** | 0.586 ± 0.035 | 0.552 ± 0.017 | 0.560 · 0.582 | 0.491 · 0.654 | 0.544 · 0.746 | 0.545 · 0.266 | 0.548 · 0.541 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.565 ± 0.034 | 0.450 ± 0.039 | 0.534 · 0.627 | 0.555 · 0.522 | 0.678 · 0.639 | 0.526 · 0.496 | 0.502 · 0.265 |
| **small ResNet, mean pool** | 0.597 ± 0.026 | 0.486 ± 0.032 | 0.518 · 0.660 | 0.540 · 0.535 | 0.721 · 0.651 | 0.510 · 0.486 | 0.565 · 0.259 |
