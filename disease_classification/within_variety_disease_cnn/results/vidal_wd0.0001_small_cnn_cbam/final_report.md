# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.0001_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.413 [0.347, 0.475] | 0.104 [0.084, 0.163] | 0.483 · 0.357 | 0.375 · 0.119 | 0.408 · 0.060 | 0.500 · 0.133 | 0.677 · 0.071 |
| **CNN + CBAM, mean pool** | 0.448 [0.403, 0.483] | 0.095 [0.087, 0.129] | 0.545 · 0.175 | 0.443 · 0.110 | 0.617 · 0.082 | 0.476 · 0.257 | 0.562 · 1.000 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.509 [0.466, 0.548] | 0.734 [0.703, 0.771] | 0.592 · 0.876 | 0.512 · 0.780 | 0.469 · 0.862 | 0.487 · 0.612 | 0.610 · 0.790 |
| **CNN + CBAM, mean pool** | 0.490 [0.443, 0.534] | 0.712 [0.682, 0.756] | 0.590 · 0.889 | 0.500 · 0.746 | 0.493 · 0.859 | 0.536 · 0.603 | 0.528 · 0.738 |
