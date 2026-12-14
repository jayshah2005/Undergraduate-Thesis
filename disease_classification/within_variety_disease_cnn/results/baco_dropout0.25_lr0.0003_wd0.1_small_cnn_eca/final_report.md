# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.609 [0.601, 0.622] | 0.474 [0.455, 0.516] | 0.524 · 0.705 | 0.500 · 0.538 | 0.525 · 0.521 | 0.500 · 0.218 | 0.500 · 0.397 |
| **CNN + ECA, mean pool** | 0.557 [0.546, 0.570] | 0.492 [0.463, 0.548] | 0.500 · 0.708 | 0.500 · 0.530 | 0.525 · 0.544 | 0.487 · 0.221 | 0.500 · 0.379 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.531 [0.482, 0.579] | 0.556 [0.510, 0.622] | 0.561 · 0.641 | 0.500 · 0.629 | 0.374 · 0.505 | 0.600 · 0.696 | 0.522 · 0.512 |
| **CNN + ECA, mean pool** | 0.498 [0.450, 0.549] | 0.547 [0.505, 0.609] | 0.531 · 0.635 | 0.531 · 0.623 | 0.460 · 0.529 | 0.500 · 0.628 | 0.444 · 0.533 |
