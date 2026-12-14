# Disease CNN: small ResNet, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_small_resnet`.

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
| **small ResNet, attention pool** | 0.535 [0.515, 0.555] | 0.527 [0.496, 0.580] | 0.500 · 0.479 | 0.500 · 0.721 | 0.471 · 0.660 | 0.463 · 0.169 | 0.500 · 0.485 |
| **small ResNet, mean pool** | 0.542 [0.514, 0.570] | 0.582 [0.542, 0.628] | 0.543 · 0.592 | 0.500 · 0.733 | 0.471 · 0.620 | 0.463 · 0.175 | 0.484 · 0.520 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet, attention pool** | 0.551 [0.500, 0.602] | 0.494 [0.425, 0.573] | 0.470 · 0.688 | 0.567 · 0.541 | 0.792 · 0.794 | 0.510 · 0.409 | 0.500 · 0.284 |
| **small ResNet, mean pool** | 0.596 [0.543, 0.648] | 0.503 [0.433, 0.583] | 0.601 · 0.688 | 0.592 · 0.579 | 0.769 · 0.817 | 0.526 · 0.406 | 0.562 · 0.283 |
