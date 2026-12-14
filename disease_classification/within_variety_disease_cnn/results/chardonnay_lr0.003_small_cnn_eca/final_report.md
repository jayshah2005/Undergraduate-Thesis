# Disease CNN: CNN + ECA, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN + ECA, attention pool** | 0.557 [0.533, 0.585] | 0.584 [0.555, 0.618] | 0.500 · 0.656 | 0.500 · 0.716 | 0.471 · 0.652 | 0.487 · 0.169 | 0.560 · 0.584 |
| **CNN + ECA, mean pool** | 0.546 [0.522, 0.570] | 0.561 [0.525, 0.604] | 0.522 · 0.554 | 0.500 · 0.694 | 0.471 · 0.602 | 0.487 · 0.212 | 0.491 · 0.579 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + ECA, attention pool** | 0.596 [0.544, 0.646] | 0.480 [0.408, 0.562] | 0.452 · 0.641 | 0.567 · 0.552 | 0.769 · 0.777 | 0.526 · 0.461 | 0.562 · 0.268 |
| **CNN + ECA, mean pool** | 0.562 [0.509, 0.614] | 0.459 [0.393, 0.538] | 0.530 · 0.674 | 0.558 · 0.533 | 0.680 · 0.748 | 0.500 · 0.420 | 0.500 · 0.252 |
