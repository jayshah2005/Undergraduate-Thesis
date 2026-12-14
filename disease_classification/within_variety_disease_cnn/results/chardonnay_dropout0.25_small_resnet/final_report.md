# Disease CNN: small ResNet, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet, attention pool** | 0.579 [0.544, 0.611] | 0.562 [0.524, 0.608] | 0.531 · 0.571 | 0.500 · 0.708 | 0.471 · 0.608 | 0.500 · 0.182 | 0.583 · 0.525 |
| **small ResNet, mean pool** | 0.546 [0.518, 0.574] | 0.588 [0.545, 0.639] | 0.547 · 0.685 | 0.500 · 0.677 | 0.471 · 0.645 | 0.463 · 0.185 | 0.515 · 0.520 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet, attention pool** | 0.561 [0.506, 0.611] | 0.504 [0.432, 0.587] | 0.447 · 0.682 | 0.558 · 0.514 | 0.763 · 0.808 | 0.510 · 0.425 | 0.537 · 0.275 |
| **small ResNet, mean pool** | 0.600 [0.550, 0.649] | 0.501 [0.433, 0.575] | 0.506 · 0.687 | 0.525 · 0.567 | 0.844 · 0.872 | 0.526 · 0.392 | 0.575 · 0.273 |
