# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet + CBAM, attention pool** | 0.523 ± 0.041 | 0.539 ± 0.031 | 0.518 · 0.643 | 0.499 · 0.673 | 0.480 · 0.624 | 0.445 · 0.239 | 0.512 · 0.500 |
| **small ResNet + CBAM, mean pool** | 0.551 ± 0.006 | 0.538 ± 0.014 | 0.520 · 0.587 | 0.506 · 0.718 | 0.501 · 0.642 | 0.430 · 0.180 | 0.565 · 0.498 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + CBAM, attention pool** | 0.528 ± 0.028 | 0.451 ± 0.019 | 0.551 · 0.673 | 0.472 · 0.530 | 0.534 · 0.519 | 0.515 · 0.405 | 0.505 · 0.246 |
| **small ResNet + CBAM, mean pool** | 0.518 ± 0.039 | 0.466 ± 0.026 | 0.542 · 0.668 | 0.528 · 0.527 | 0.509 · 0.729 | 0.522 · 0.399 | 0.505 · 0.242 |
