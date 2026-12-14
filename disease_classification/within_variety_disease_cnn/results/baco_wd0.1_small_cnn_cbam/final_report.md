# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.617 [0.583, 0.648] | 0.529 [0.487, 0.588] | 0.500 · 0.581 | 0.585 · 0.584 | 0.500 · 0.349 | 0.500 · 0.195 | 0.556 · 0.598 |
| **CNN + CBAM, mean pool** | 0.595 [0.580, 0.608] | 0.521 [0.485, 0.580] | 0.500 · 0.666 | 0.485 · 0.668 | 0.500 · 0.392 | 0.500 · 0.254 | 0.500 · 0.560 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.518 [0.476, 0.559] | 0.531 [0.499, 0.581] | 0.569 · 0.633 | 0.539 · 0.577 | 0.476 · 0.527 | 0.500 · 0.647 | 0.500 · 0.470 |
| **CNN + CBAM, mean pool** | 0.490 [0.461, 0.518] | 0.516 [0.483, 0.560] | 0.500 · 0.623 | 0.500 · 0.591 | 0.427 · 0.530 | 0.500 · 0.637 | 0.417 · 0.509 |
