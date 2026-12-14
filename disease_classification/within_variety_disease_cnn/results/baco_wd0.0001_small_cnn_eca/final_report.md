# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + ECA, attention pool** | 0.580 [0.551, 0.610] | 0.493 [0.458, 0.548] | 0.500 · 0.663 | 0.514 · 0.561 | 0.500 · 0.371 | 0.500 · 0.255 | 0.476 · 0.369 |
| **CNN + ECA, mean pool** | 0.561 [0.540, 0.582] | 0.471 [0.456, 0.509] | 0.500 · 0.681 | 0.487 · 0.508 | 0.500 · 0.469 | 0.500 · 0.282 | 0.500 · 0.433 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.508 [0.461, 0.556] | 0.568 [0.521, 0.630] | 0.509 · 0.640 | 0.385 · 0.619 | 0.449 · 0.529 | 0.500 · 0.668 | 0.559 · 0.556 |
| **CNN + ECA, mean pool** | 0.496 [0.440, 0.551] | 0.539 [0.492, 0.601] | 0.438 · 0.626 | 0.583 · 0.594 | 0.449 · 0.522 | 0.500 · 0.603 | 0.478 · 0.520 |
