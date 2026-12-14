# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + CBAM, attention pool** | 0.600 [0.587, 0.612] | 0.471 [0.450, 0.516] | 0.483 · 0.634 | 0.500 · 0.460 | 0.500 · 0.571 | 0.500 · 0.268 | 0.517 · 0.437 |
| **CNN + CBAM, mean pool** | 0.587 [0.562, 0.612] | 0.527 [0.489, 0.580] | 0.500 · 0.678 | 0.473 · 0.602 | 0.500 · 0.436 | 0.500 · 0.166 | 0.493 · 0.388 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.535 [0.492, 0.584] | 0.565 [0.529, 0.613] | 0.500 · 0.598 | 0.544 · 0.670 | 0.411 · 0.473 | 0.640 · 0.698 | 0.494 · 0.643 |
| **CNN + CBAM, mean pool** | 0.520 [0.468, 0.572] | 0.571 [0.526, 0.641] | 0.484 · 0.791 | 0.490 · 0.636 | 0.413 · 0.508 | 0.560 · 0.652 | 0.490 · 0.520 |
