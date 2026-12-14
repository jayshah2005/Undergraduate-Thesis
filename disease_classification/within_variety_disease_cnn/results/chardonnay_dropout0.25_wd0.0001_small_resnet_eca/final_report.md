# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.560 [0.529, 0.591] | 0.568 [0.534, 0.610] | 0.503 · 0.551 | 0.500 · 0.716 | 0.471 · 0.687 | 0.475 · 0.186 | 0.562 · 0.545 |
| **small ResNet + ECA, mean pool** | 0.580 [0.552, 0.604] | 0.584 [0.557, 0.618] | 0.500 · 0.721 | 0.500 · 0.693 | 0.471 · 0.616 | 0.487 · 0.188 | 0.631 · 0.555 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + ECA, attention pool** | 0.615 [0.564, 0.663] | 0.480 [0.412, 0.556] | 0.569 · 0.678 | 0.550 · 0.556 | 0.767 · 0.786 | 0.526 · 0.366 | 0.512 · 0.258 |
| **small ResNet + ECA, mean pool** | 0.565 [0.513, 0.617] | 0.482 [0.414, 0.558] | 0.454 · 0.684 | 0.575 · 0.557 | 0.742 · 0.792 | 0.526 · 0.368 | 0.550 · 0.255 |
