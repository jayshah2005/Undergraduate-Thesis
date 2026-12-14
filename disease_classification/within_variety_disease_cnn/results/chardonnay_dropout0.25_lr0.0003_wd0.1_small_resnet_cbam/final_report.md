# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet + CBAM, attention pool** | 0.539 [0.519, 0.555] | 0.543 [0.510, 0.596] | 0.500 · 0.607 | 0.500 · 0.647 | 0.456 · 0.625 | 0.525 · 0.215 | 0.500 · 0.539 |
| **small ResNet + CBAM, mean pool** | 0.560 [0.528, 0.592] | 0.580 [0.537, 0.635] | 0.522 · 0.703 | 0.500 · 0.746 | 0.471 · 0.661 | 0.425 · 0.167 | 0.594 · 0.540 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + CBAM, attention pool** | 0.559 [0.508, 0.608] | 0.471 [0.402, 0.549] | 0.471 · 0.684 | 0.525 · 0.514 | 0.538 · 0.664 | 0.510 · 0.409 | 0.575 · 0.273 |
| **small ResNet + CBAM, mean pool** | 0.562 [0.507, 0.615] | 0.488 [0.419, 0.566] | 0.490 · 0.673 | 0.617 · 0.533 | 0.693 · 0.720 | 0.510 · 0.394 | 0.475 · 0.220 |
