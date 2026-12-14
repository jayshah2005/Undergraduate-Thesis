# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.568 [0.539, 0.599] | 0.508 [0.468, 0.561] | 0.500 · 0.697 | 0.449 · 0.531 | 0.525 · 0.535 | 0.500 · 0.203 | 0.500 · 0.384 |
| **CNN + ECA, mean pool** | 0.556 [0.556, 0.556] | 0.476 [0.454, 0.522] | 0.500 · 0.672 | 0.500 · 0.519 | 0.500 · 0.527 | 0.500 · 0.210 | 0.500 · 0.398 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.538 [0.482, 0.592] | 0.565 [0.515, 0.634] | 0.606 · 0.698 | 0.560 · 0.578 | 0.488 · 0.514 | 0.560 · 0.666 | 0.442 · 0.501 |
| **CNN + ECA, mean pool** | 0.527 [0.473, 0.580] | 0.551 [0.511, 0.614] | 0.543 · 0.666 | 0.583 · 0.594 | 0.444 · 0.501 | 0.540 · 0.640 | 0.503 · 0.471 |
