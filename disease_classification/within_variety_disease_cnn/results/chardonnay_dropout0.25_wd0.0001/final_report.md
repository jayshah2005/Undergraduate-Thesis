# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001`.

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
| **CNN, attention pool** | 0.547 ± 0.023 | 0.563 ± 0.029 | 0.488 · 0.548 | 0.498 · 0.710 | 0.474 · 0.658 | 0.483 · 0.173 | 0.521 · 0.502 |
| **CNN, mean pool** | 0.553 ± 0.031 | 0.575 ± 0.036 | 0.537 · 0.672 | 0.508 · 0.707 | 0.486 · 0.672 | 0.465 · 0.217 | 0.533 · 0.513 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.538 ± 0.061 | 0.455 ± 0.056 | 0.572 · 0.680 | 0.562 · 0.543 | 0.565 · 0.533 | 0.487 · 0.389 | 0.520 · 0.254 |
| **CNN, mean pool** | 0.533 ± 0.010 | 0.452 ± 0.022 | 0.501 · 0.673 | 0.557 · 0.555 | 0.579 · 0.584 | 0.504 · 0.391 | 0.488 · 0.244 |
