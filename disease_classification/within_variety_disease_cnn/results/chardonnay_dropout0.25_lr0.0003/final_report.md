# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN, attention pool** | 0.515 ± 0.028 | 0.548 ± 0.041 | 0.456 · 0.594 | 0.506 · 0.681 | 0.483 · 0.640 | 0.473 · 0.253 | 0.541 · 0.513 |
| **CNN, mean pool** | 0.526 ± 0.013 | 0.556 ± 0.011 | 0.479 · 0.580 | 0.487 · 0.696 | 0.486 · 0.661 | 0.473 · 0.228 | 0.513 · 0.510 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.538 ± 0.026 | 0.470 ± 0.014 | 0.536 · 0.673 | 0.570 · 0.532 | 0.546 · 0.538 | 0.510 · 0.409 | 0.542 · 0.239 |
| **CNN, mean pool** | 0.547 ± 0.050 | 0.464 ± 0.038 | 0.555 · 0.670 | 0.548 · 0.549 | 0.620 · 0.733 | 0.510 · 0.436 | 0.537 · 0.236 |
