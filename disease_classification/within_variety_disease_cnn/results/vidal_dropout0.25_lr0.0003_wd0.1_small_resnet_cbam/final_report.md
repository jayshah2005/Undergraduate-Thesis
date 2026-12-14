# Disease CNN: small ResNet + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet + CBAM, attention pool** | 0.414 [0.343, 0.489] | 0.086 [0.080, 0.109] | 0.643 · 0.403 | 0.364 · 0.110 | 0.482 · 0.073 | 0.488 · 0.294 | 0.500 · 0.055 |
| **small ResNet + CBAM, mean pool** | 0.462 [0.412, 0.507] | 0.113 [0.099, 0.158] | 0.500 · 0.341 | 0.527 · 0.156 | 0.617 · 0.126 | 0.488 · 0.304 | 0.500 · 0.044 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + CBAM, attention pool** | 0.489 [0.447, 0.533] | 0.705 [0.672, 0.752] | 0.579 · 0.881 | 0.592 · 0.711 | 0.500 · 0.852 | 0.495 · 0.639 | 0.514 · 0.708 |
| **small ResNet + CBAM, mean pool** | 0.505 [0.456, 0.553] | 0.722 [0.687, 0.770] | 0.579 · 0.891 | 0.620 · 0.716 | 0.469 · 0.860 | 0.508 · 0.653 | 0.512 · 0.778 |
