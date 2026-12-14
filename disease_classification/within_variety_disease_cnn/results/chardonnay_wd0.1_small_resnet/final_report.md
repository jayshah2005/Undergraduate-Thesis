# Disease CNN: small ResNet, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.1_small_resnet`.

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
| **small ResNet, attention pool** | 0.545 [0.518, 0.573] | 0.593 [0.565, 0.627] | 0.500 · 0.692 | 0.500 · 0.753 | 0.471 · 0.601 | 0.475 · 0.178 | 0.512 · 0.481 |
| **small ResNet, mean pool** | 0.537 [0.505, 0.569] | 0.583 [0.554, 0.620] | 0.500 · 0.730 | 0.500 · 0.708 | 0.471 · 0.621 | 0.438 · 0.167 | 0.516 · 0.546 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet, attention pool** | 0.556 [0.508, 0.602] | 0.448 [0.387, 0.520] | 0.534 · 0.687 | 0.542 · 0.529 | 0.833 · 0.831 | 0.526 · 0.451 | 0.463 · 0.252 |
| **small ResNet, mean pool** | 0.550 [0.501, 0.599] | 0.481 [0.414, 0.553] | 0.548 · 0.692 | 0.567 · 0.570 | 0.661 · 0.606 | 0.500 · 0.386 | 0.475 · 0.250 |
