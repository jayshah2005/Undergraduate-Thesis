# Disease CNN: small ResNet + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.0003_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet + CBAM, attention pool** | 0.560 ± 0.026 | 0.540 ± 0.022 | 0.553 · 0.631 | 0.493 · 0.628 | 0.504 · 0.670 | 0.495 · 0.263 | 0.530 · 0.517 |
| **small ResNet + CBAM, mean pool** | 0.536 ± 0.055 | 0.552 ± 0.050 | 0.502 · 0.624 | 0.479 · 0.679 | 0.486 · 0.663 | 0.553 · 0.304 | 0.541 · 0.517 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + CBAM, attention pool** | 0.528 ± 0.032 | 0.444 ± 0.052 | 0.519 · 0.682 | 0.522 · 0.528 | 0.673 · 0.557 | 0.527 · 0.498 | 0.465 · 0.233 |
| **small ResNet + CBAM, mean pool** | 0.529 ± 0.059 | 0.470 ± 0.056 | 0.523 · 0.695 | 0.505 · 0.532 | 0.649 · 0.731 | 0.520 · 0.515 | 0.520 · 0.248 |
