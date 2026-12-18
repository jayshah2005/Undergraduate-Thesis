# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.539 ± 0.039 | 0.529 ± 0.034 | 0.479 · 0.544 | 0.509 · 0.694 | 0.486 · 0.640 | 0.463 · 0.170 | 0.530 · 0.513 |
| **small ResNet + ECA, mean pool** | 0.553 ± 0.028 | 0.559 ± 0.018 | 0.491 · 0.608 | 0.500 · 0.696 | 0.507 · 0.655 | 0.465 · 0.227 | 0.534 · 0.525 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + ECA, attention pool** | 0.548 ± 0.056 | 0.459 ± 0.026 | 0.559 · 0.670 | 0.538 · 0.535 | 0.622 · 0.764 | 0.523 · 0.369 | 0.533 · 0.260 |
| **small ResNet + ECA, mean pool** | 0.527 ± 0.049 | 0.458 ± 0.018 | 0.511 · 0.678 | 0.540 · 0.540 | 0.548 · 0.729 | 0.500 · 0.393 | 0.522 · 0.240 |
