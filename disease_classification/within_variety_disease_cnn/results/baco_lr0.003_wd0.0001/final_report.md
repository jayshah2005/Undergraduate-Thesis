# Disease CNN: CNN, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN, attention pool** | 0.534 [0.504, 0.563] | 0.476 [0.445, 0.528] | 0.500 · 0.571 | 0.531 · 0.673 | 0.500 · 0.467 | 0.412 · 0.184 | 0.500 · 0.483 |
| **CNN, mean pool** | 0.551 [0.512, 0.588] | 0.522 [0.478, 0.578] | 0.524 · 0.681 | 0.576 · 0.550 | 0.500 · 0.544 | 0.425 · 0.195 | 0.500 · 0.543 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN, attention pool** | 0.502 [0.458, 0.548] | 0.556 [0.516, 0.619] | 0.573 · 0.718 | 0.420 · 0.593 | 0.505 · 0.523 | 0.500 · 0.674 | 0.394 · 0.439 |
| **CNN, mean pool** | 0.489 [0.433, 0.545] | 0.544 [0.504, 0.605] | 0.575 · 0.770 | 0.440 · 0.628 | 0.388 · 0.500 | 0.560 · 0.693 | 0.471 · 0.470 |
