# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + ECA, attention pool** | 0.464 ± 0.050 | 0.099 ± 0.008 | 0.563 · 0.278 | 0.442 · 0.124 | 0.520 · 0.116 | 0.520 · 0.238 | 0.598 · 0.097 |
| **CNN + ECA, mean pool** | 0.430 ± 0.050 | 0.105 ± 0.020 | 0.499 · 0.206 | 0.475 · 0.152 | 0.589 · 0.126 | 0.510 · 0.256 | 0.500 · 0.048 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.507 ± 0.025 | 0.720 ± 0.012 | 0.630 · 0.875 | 0.557 · 0.753 | 0.495 · 0.858 | 0.509 · 0.591 | 0.527 · 0.766 |
| **CNN + ECA, mean pool** | 0.529 ± 0.049 | 0.728 ± 0.014 | 0.620 · 0.881 | 0.628 · 0.753 | 0.522 · 0.847 | 0.478 · 0.623 | 0.525 · 0.755 |
