# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet, attention pool** | 0.426 [0.381, 0.469] | 0.111 [0.095, 0.156] | 0.500 · 0.352 | 0.413 · 0.110 | 0.532 · 0.216 | 0.500 · 0.215 | 0.510 · 0.068 |
| **small ResNet, mean pool** | 0.471 [0.418, 0.534] | 0.098 [0.088, 0.131] | 0.500 · 0.138 | 0.515 · 0.175 | 0.543 · 0.087 | 0.601 · 0.291 | 0.500 · 0.084 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.497 [0.445, 0.551] | 0.748 [0.707, 0.795] | 0.555 · 0.873 | 0.592 · 0.759 | 0.469 · 0.870 | 0.484 · 0.630 | 0.514 · 0.788 |
| **small ResNet, mean pool** | 0.530 [0.487, 0.575] | 0.723 [0.687, 0.774] | 0.724 · 0.895 | 0.521 · 0.706 | 0.500 · 0.893 | 0.605 · 0.656 | 0.529 · 0.783 |
