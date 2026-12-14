# Disease CNN: CNN + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN + CBAM, attention pool** | 0.566 [0.543, 0.591] | 0.572 [0.537, 0.614] | 0.522 · 0.548 | 0.526 · 0.746 | 0.486 · 0.596 | 0.463 · 0.148 | 0.496 · 0.487 |
| **CNN + CBAM, mean pool** | 0.552 [0.524, 0.579] | 0.561 [0.520, 0.612] | 0.500 · 0.651 | 0.500 · 0.630 | 0.471 · 0.608 | 0.487 · 0.203 | 0.477 · 0.489 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + CBAM, attention pool** | 0.591 [0.534, 0.644] | 0.494 [0.425, 0.577] | 0.474 · 0.645 | 0.592 · 0.543 | 0.777 · 0.860 | 0.510 · 0.408 | 0.588 · 0.271 |
| **CNN + CBAM, mean pool** | 0.608 [0.556, 0.659] | 0.521 [0.454, 0.601] | 0.550 · 0.696 | 0.567 · 0.517 | 0.763 · 0.836 | 0.526 · 0.419 | 0.575 · 0.281 |
