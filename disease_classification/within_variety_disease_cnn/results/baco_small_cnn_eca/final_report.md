# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + ECA, attention pool** | 0.533 ± 0.037 | 0.465 ± 0.020 | 0.526 · 0.646 | 0.513 · 0.550 | 0.500 · 0.410 | 0.485 · 0.213 | 0.496 · 0.399 |
| **CNN + ECA, mean pool** | 0.534 ± 0.022 | 0.483 ± 0.023 | 0.513 · 0.597 | 0.493 · 0.551 | 0.497 · 0.448 | 0.497 · 0.230 | 0.498 · 0.428 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.520 ± 0.033 | 0.564 ± 0.020 | 0.506 · 0.709 | 0.510 · 0.629 | 0.468 · 0.538 | 0.548 · 0.666 | 0.499 · 0.530 |
| **CNN + ECA, mean pool** | 0.496 ± 0.040 | 0.575 ± 0.054 | 0.507 · 0.736 | 0.487 · 0.606 | 0.464 · 0.522 | 0.532 · 0.644 | 0.461 · 0.505 |
