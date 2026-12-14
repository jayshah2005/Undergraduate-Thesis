# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.600 [0.585, 0.615] | 0.496 [0.465, 0.553] | 0.524 · 0.638 | 0.503 · 0.533 | 0.500 · 0.344 | 0.487 · 0.194 | 0.500 · 0.375 |
| **CNN + CBAM, mean pool** | 0.574 [0.552, 0.593] | 0.472 [0.450, 0.514] | 0.500 · 0.651 | 0.407 · 0.596 | 0.482 · 0.432 | 0.500 · 0.243 | 0.500 · 0.401 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.505 [0.468, 0.545] | 0.553 [0.518, 0.610] | 0.523 · 0.671 | 0.500 · 0.610 | 0.497 · 0.586 | 0.500 · 0.658 | 0.450 · 0.492 |
| **CNN + CBAM, mean pool** | 0.498 [0.451, 0.548] | 0.550 [0.510, 0.616] | 0.526 · 0.737 | 0.398 · 0.584 | 0.472 · 0.506 | 0.500 · 0.651 | 0.500 · 0.444 |
