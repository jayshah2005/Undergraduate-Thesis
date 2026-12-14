# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.582 [0.559, 0.607] | 0.474 [0.452, 0.521] | 0.500 · 0.645 | 0.436 · 0.593 | 0.500 · 0.298 | 0.500 · 0.238 | 0.517 · 0.405 |
| **CNN + CBAM, mean pool** | 0.561 [0.540, 0.582] | 0.533 [0.502, 0.586] | 0.500 · 0.637 | 0.509 · 0.578 | 0.500 · 0.586 | 0.487 · 0.277 | 0.500 · 0.477 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.536 [0.493, 0.585] | 0.539 [0.502, 0.597] | 0.484 · 0.611 | 0.489 · 0.548 | 0.490 · 0.479 | 0.620 · 0.687 | 0.508 · 0.463 |
| **CNN + CBAM, mean pool** | 0.460 [0.412, 0.511] | 0.517 [0.485, 0.574] | 0.507 · 0.694 | 0.416 · 0.585 | 0.407 · 0.504 | 0.500 · 0.713 | 0.404 · 0.420 |
