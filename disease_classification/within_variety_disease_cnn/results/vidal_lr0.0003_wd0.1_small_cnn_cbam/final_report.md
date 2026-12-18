# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + CBAM, attention pool** | 0.487 ± 0.051 | 0.109 ± 0.023 | 0.484 · 0.270 | 0.488 · 0.178 | 0.514 · 0.163 | 0.507 · 0.204 | 0.506 · 0.207 |
| **CNN + CBAM, mean pool** | 0.487 ± 0.067 | 0.121 ± 0.017 | 0.492 · 0.205 | 0.472 · 0.159 | 0.557 · 0.152 | 0.533 · 0.279 | 0.552 · 0.221 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.498 ± 0.030 | 0.717 ± 0.023 | 0.568 · 0.847 | 0.528 · 0.710 | 0.543 · 0.861 | 0.462 · 0.575 | 0.550 · 0.749 |
| **CNN + CBAM, mean pool** | 0.533 ± 0.046 | 0.730 ± 0.027 | 0.574 · 0.868 | 0.557 · 0.707 | 0.562 · 0.853 | 0.503 · 0.613 | 0.560 · 0.728 |
