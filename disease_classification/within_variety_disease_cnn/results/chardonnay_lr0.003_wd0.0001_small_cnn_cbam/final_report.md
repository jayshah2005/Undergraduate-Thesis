# Disease CNN: CNN + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.0001_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.567 [0.543, 0.591] | 0.567 [0.522, 0.625] | 0.500 · 0.625 | 0.500 · 0.682 | 0.471 · 0.636 | 0.487 · 0.163 | 0.502 · 0.525 |
| **CNN + CBAM, mean pool** | 0.535 [0.519, 0.550] | 0.556 [0.522, 0.594] | 0.500 · 0.498 | 0.500 · 0.684 | 0.471 · 0.635 | 0.463 · 0.154 | 0.517 · 0.549 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN + CBAM, attention pool** | 0.595 [0.545, 0.645] | 0.504 [0.436, 0.582] | 0.598 · 0.731 | 0.558 · 0.562 | 0.871 · 0.886 | 0.494 · 0.423 | 0.537 · 0.259 |
| **CNN + CBAM, mean pool** | 0.564 [0.508, 0.622] | 0.485 [0.418, 0.566] | 0.518 · 0.643 | 0.550 · 0.545 | 0.749 · 0.854 | 0.526 · 0.417 | 0.537 · 0.271 |
