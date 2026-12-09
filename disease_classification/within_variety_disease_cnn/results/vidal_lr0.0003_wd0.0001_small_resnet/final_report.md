# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.445 [0.380, 0.501] | 0.092 [0.081, 0.138] | 0.556 · 0.151 | 0.492 · 0.151 | 0.521 · 0.148 | 0.500 · 0.390 | 0.510 · 0.079 |
| **small ResNet, mean pool** | 0.396 [0.333, 0.463] | 0.087 [0.080, 0.108] | 0.503 · 0.156 | 0.451 · 0.141 | 0.511 · 0.075 | 0.500 · 0.293 | 0.510 · 0.051 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.531 [0.485, 0.578] | 0.729 [0.691, 0.780] | 0.697 · 0.889 | 0.620 · 0.729 | 0.469 · 0.867 | 0.525 · 0.632 | 0.514 · 0.752 |
| **small ResNet, mean pool** | 0.498 [0.448, 0.545] | 0.715 [0.687, 0.754] | 0.583 · 0.889 | 0.528 · 0.736 | 0.512 · 0.861 | 0.519 · 0.616 | 0.527 · 0.798 |
