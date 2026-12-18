# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + CBAM, attention pool** | 0.502 ± 0.033 | 0.102 ± 0.008 | 0.532 · 0.214 | 0.533 · 0.187 | 0.501 · 0.083 | 0.514 · 0.218 | 0.552 · 0.179 |
| **CNN + CBAM, mean pool** | 0.450 ± 0.036 | 0.107 ± 0.008 | 0.514 · 0.229 | 0.477 · 0.216 | 0.579 · 0.096 | 0.504 · 0.179 | 0.556 · 0.077 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.489 ± 0.024 | 0.709 ± 0.020 | 0.576 · 0.841 | 0.521 · 0.752 | 0.512 · 0.854 | 0.494 · 0.604 | 0.544 · 0.764 |
| **CNN + CBAM, mean pool** | 0.523 ± 0.036 | 0.733 ± 0.006 | 0.604 · 0.876 | 0.528 · 0.699 | 0.531 · 0.863 | 0.498 · 0.608 | 0.527 · 0.733 |
