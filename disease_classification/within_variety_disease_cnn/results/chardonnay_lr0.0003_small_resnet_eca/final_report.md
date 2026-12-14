# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet + ECA, attention pool** | 0.572 [0.541, 0.600] | 0.573 [0.533, 0.618] | 0.522 · 0.646 | 0.500 · 0.681 | 0.471 · 0.667 | 0.475 · 0.211 | 0.603 · 0.553 |
| **small ResNet + ECA, mean pool** | 0.561 [0.526, 0.596] | 0.573 [0.541, 0.614] | 0.560 · 0.647 | 0.500 · 0.705 | 0.471 · 0.612 | 0.463 · 0.174 | 0.590 · 0.561 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + ECA, attention pool** | 0.558 [0.503, 0.609] | 0.459 [0.389, 0.537] | 0.516 · 0.666 | 0.542 · 0.514 | 0.765 · 0.664 | 0.510 · 0.389 | 0.525 · 0.246 |
| **small ResNet + ECA, mean pool** | 0.564 [0.514, 0.613] | 0.489 [0.418, 0.566] | 0.511 · 0.676 | 0.592 · 0.543 | 0.622 · 0.796 | 0.510 · 0.387 | 0.613 · 0.268 |
