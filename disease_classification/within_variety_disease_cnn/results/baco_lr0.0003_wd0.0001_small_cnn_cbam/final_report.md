# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.605 [0.570, 0.640] | 0.535 [0.488, 0.596] | 0.542 · 0.646 | 0.500 · 0.645 | 0.550 · 0.564 | 0.500 · 0.264 | 0.545 · 0.579 |
| **CNN + CBAM, mean pool** | 0.591 [0.554, 0.629] | 0.486 [0.456, 0.536] | 0.507 · 0.676 | 0.482 · 0.514 | 0.514 · 0.514 | 0.500 · 0.150 | 0.521 · 0.386 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.507 [0.456, 0.561] | 0.562 [0.516, 0.622] | 0.418 · 0.681 | 0.482 · 0.604 | 0.498 · 0.526 | 0.600 · 0.715 | 0.444 · 0.484 |
| **CNN + CBAM, mean pool** | 0.515 [0.459, 0.570] | 0.542 [0.498, 0.603] | 0.531 · 0.620 | 0.591 · 0.595 | 0.407 · 0.529 | 0.520 · 0.663 | 0.482 · 0.500 |
