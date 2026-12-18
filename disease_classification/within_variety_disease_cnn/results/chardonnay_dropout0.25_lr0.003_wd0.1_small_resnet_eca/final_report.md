# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet + ECA, attention pool** | 0.529 ± 0.037 | 0.554 ± 0.034 | 0.495 · 0.565 | 0.505 · 0.719 | 0.477 · 0.664 | 0.443 · 0.207 | 0.518 · 0.507 |
| **small ResNet + ECA, mean pool** | 0.542 ± 0.012 | 0.567 ± 0.028 | 0.507 · 0.637 | 0.497 · 0.716 | 0.481 · 0.663 | 0.460 · 0.181 | 0.511 · 0.503 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + ECA, attention pool** | 0.561 ± 0.031 | 0.473 ± 0.025 | 0.542 · 0.669 | 0.560 · 0.551 | 0.570 · 0.574 | 0.502 · 0.409 | 0.568 · 0.259 |
| **small ResNet + ECA, mean pool** | 0.569 ± 0.025 | 0.500 ± 0.026 | 0.549 · 0.680 | 0.545 · 0.556 | 0.666 · 0.701 | 0.502 · 0.406 | 0.492 · 0.261 |
