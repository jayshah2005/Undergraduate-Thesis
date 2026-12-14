# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.562 [0.549, 0.576] | 0.523 [0.481, 0.580] | 0.500 · 0.661 | 0.515 · 0.591 | 0.500 · 0.554 | 0.500 · 0.161 | 0.500 · 0.586 |
| **CNN + ECA, mean pool** | 0.569 [0.549, 0.591] | 0.505 [0.468, 0.558] | 0.500 · 0.676 | 0.527 · 0.586 | 0.500 · 0.520 | 0.500 · 0.234 | 0.500 · 0.401 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.492 [0.455, 0.531] | 0.536 [0.501, 0.594] | 0.568 · 0.684 | 0.390 · 0.609 | 0.456 · 0.499 | 0.520 · 0.672 | 0.458 · 0.465 |
| **CNN + ECA, mean pool** | 0.512 [0.475, 0.551] | 0.612 [0.563, 0.672] | 0.500 · 0.775 | 0.398 · 0.631 | 0.493 · 0.561 | 0.540 · 0.690 | 0.508 · 0.547 |
