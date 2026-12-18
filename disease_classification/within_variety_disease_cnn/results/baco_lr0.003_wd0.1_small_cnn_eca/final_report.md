# Disease CNN: CNN + ECA, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + ECA, attention pool** | 0.538 ± 0.057 | 0.491 ± 0.041 | 0.522 · 0.629 | 0.459 · 0.548 | 0.508 · 0.507 | 0.505 · 0.236 | 0.500 · 0.436 |
| **CNN + ECA, mean pool** | 0.550 ± 0.023 | 0.503 ± 0.029 | 0.512 · 0.680 | 0.495 · 0.531 | 0.500 · 0.451 | 0.520 · 0.300 | 0.504 · 0.474 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + ECA, attention pool** | 0.503 ± 0.014 | 0.569 ± 0.025 | 0.520 · 0.690 | 0.448 · 0.619 | 0.478 · 0.550 | 0.528 · 0.607 | 0.476 · 0.487 |
| **CNN + ECA, mean pool** | 0.501 ± 0.031 | 0.555 ± 0.040 | 0.498 · 0.700 | 0.498 · 0.600 | 0.442 · 0.542 | 0.532 · 0.623 | 0.471 · 0.504 |
