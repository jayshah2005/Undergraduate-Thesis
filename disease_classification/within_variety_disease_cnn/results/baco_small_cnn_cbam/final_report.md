# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + CBAM, attention pool** | 0.547 ± 0.050 | 0.509 ± 0.022 | 0.477 · 0.617 | 0.505 · 0.596 | 0.494 · 0.496 | 0.495 · 0.200 | 0.473 · 0.409 |
| **CNN + CBAM, mean pool** | 0.570 ± 0.039 | 0.497 ± 0.025 | 0.513 · 0.626 | 0.524 · 0.596 | 0.489 · 0.492 | 0.495 · 0.264 | 0.501 · 0.489 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.498 ± 0.030 | 0.542 ± 0.024 | 0.474 · 0.729 | 0.532 · 0.638 | 0.478 · 0.545 | 0.524 · 0.643 | 0.431 · 0.481 |
| **CNN + CBAM, mean pool** | 0.499 ± 0.014 | 0.531 ± 0.016 | 0.513 · 0.717 | 0.499 · 0.570 | 0.464 · 0.551 | 0.532 · 0.630 | 0.472 · 0.464 |
