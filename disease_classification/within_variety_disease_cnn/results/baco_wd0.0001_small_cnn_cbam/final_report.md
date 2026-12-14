# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.567 [0.553, 0.584] | 0.513 [0.476, 0.568] | 0.500 · 0.644 | 0.534 · 0.615 | 0.500 · 0.441 | 0.500 · 0.229 | 0.500 · 0.393 |
| **CNN + CBAM, mean pool** | 0.593 [0.567, 0.619] | 0.536 [0.506, 0.583] | 0.500 · 0.647 | 0.523 · 0.531 | 0.500 · 0.521 | 0.500 · 0.257 | 0.500 · 0.440 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.485 [0.441, 0.529] | 0.541 [0.509, 0.591] | 0.481 · 0.705 | 0.536 · 0.596 | 0.441 · 0.488 | 0.500 · 0.673 | 0.500 · 0.535 |
| **CNN + CBAM, mean pool** | 0.492 [0.442, 0.543] | 0.543 [0.502, 0.602] | 0.359 · 0.670 | 0.518 · 0.631 | 0.495 · 0.552 | 0.580 · 0.707 | 0.429 · 0.453 |
