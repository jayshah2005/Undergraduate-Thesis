# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.540 ± 0.036 | 0.540 ± 0.021 | 0.487 · 0.528 | 0.504 · 0.717 | 0.489 · 0.645 | 0.490 · 0.243 | 0.516 · 0.499 |
| **small ResNet + ECA, mean pool** | 0.559 ± 0.014 | 0.568 ± 0.013 | 0.529 · 0.636 | 0.515 · 0.720 | 0.489 · 0.683 | 0.455 · 0.174 | 0.565 · 0.541 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + ECA, attention pool** | 0.507 ± 0.044 | 0.460 ± 0.038 | 0.538 · 0.671 | 0.547 · 0.552 | 0.548 · 0.603 | 0.505 · 0.409 | 0.470 · 0.235 |
| **small ResNet + ECA, mean pool** | 0.559 ± 0.024 | 0.474 ± 0.020 | 0.562 · 0.679 | 0.558 · 0.554 | 0.638 · 0.628 | 0.511 · 0.410 | 0.500 · 0.256 |
