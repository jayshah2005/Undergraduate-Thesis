# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + CBAM, attention pool** | 0.360 [0.313, 0.416] | 0.083 [0.077, 0.105] | 0.480 · 0.170 | 0.250 · 0.107 | 0.543 · 0.064 | 0.488 · 0.232 | 0.552 · 0.543 |
| **CNN + CBAM, mean pool** | 0.452 [0.388, 0.514] | 0.110 [0.089, 0.191] | 0.472 · 0.150 | 0.587 · 0.231 | 0.574 · 0.100 | 0.500 · 0.279 | 0.521 · 0.281 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.516 [0.466, 0.564] | 0.720 [0.688, 0.768] | 0.590 · 0.881 | 0.556 · 0.732 | 0.547 · 0.868 | 0.508 · 0.592 | 0.513 · 0.743 |
| **CNN + CBAM, mean pool** | 0.543 [0.490, 0.596] | 0.742 [0.707, 0.792] | 0.669 · 0.892 | 0.524 · 0.754 | 0.621 · 0.864 | 0.484 · 0.620 | 0.527 · 0.752 |
