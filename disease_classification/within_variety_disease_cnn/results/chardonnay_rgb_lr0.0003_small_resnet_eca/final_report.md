# Disease CNN: small ResNet + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.564 ± 0.016 | 0.576 ± 0.028 | 0.463 · 0.626 | 0.538 · 0.685 | 0.508 · 0.694 | 0.533 · 0.268 | 0.562 · 0.525 |
| **small ResNet + ECA, mean pool** | 0.534 ± 0.049 | 0.561 ± 0.046 | 0.527 · 0.666 | 0.479 · 0.641 | 0.500 · 0.704 | 0.517 · 0.303 | 0.552 · 0.540 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + ECA, attention pool** | 0.568 ± 0.026 | 0.488 ± 0.027 | 0.539 · 0.689 | 0.547 · 0.521 | 0.639 · 0.620 | 0.504 · 0.504 | 0.562 · 0.254 |
| **small ResNet + ECA, mean pool** | 0.560 ± 0.027 | 0.497 ± 0.022 | 0.544 · 0.681 | 0.533 · 0.524 | 0.691 · 0.693 | 0.502 · 0.506 | 0.520 · 0.252 |
