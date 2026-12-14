# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.593 [0.567, 0.619] | 0.476 [0.458, 0.513] | 0.524 · 0.720 | 0.473 · 0.620 | 0.500 · 0.553 | 0.537 · 0.215 | 0.500 · 0.384 |
| **CNN + ECA, mean pool** | 0.566 [0.544, 0.588] | 0.519 [0.482, 0.582] | 0.500 · 0.701 | 0.500 · 0.528 | 0.525 · 0.597 | 0.487 · 0.232 | 0.539 · 0.462 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.489 [0.433, 0.545] | 0.538 [0.497, 0.606] | 0.528 · 0.626 | 0.625 · 0.579 | 0.441 · 0.517 | 0.440 · 0.506 | 0.380 · 0.474 |
| **CNN + ECA, mean pool** | 0.496 [0.445, 0.548] | 0.550 [0.506, 0.615] | 0.590 · 0.660 | 0.516 · 0.641 | 0.385 · 0.483 | 0.500 · 0.631 | 0.439 · 0.519 |
