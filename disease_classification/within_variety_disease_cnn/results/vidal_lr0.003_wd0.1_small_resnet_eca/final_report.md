# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet + ECA, attention pool** | 0.468 [0.396, 0.545] | 0.097 [0.084, 0.137] | 0.540 · 0.237 | 0.466 · 0.115 | 0.628 · 0.092 | 0.500 · 0.206 | 0.646 · 0.533 |
| **small ResNet + ECA, mean pool** | 0.412 [0.359, 0.462] | 0.096 [0.089, 0.137] | 0.495 · 0.163 | 0.500 · 0.101 | 0.532 · 0.140 | 0.500 · 0.293 | 0.500 · 0.233 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.503 [0.453, 0.552] | 0.727 [0.689, 0.774] | 0.618 · 0.851 | 0.540 · 0.754 | 0.481 · 0.853 | 0.491 · 0.604 | 0.555 · 0.777 |
| **small ResNet + ECA, mean pool** | 0.539 [0.484, 0.591] | 0.744 [0.704, 0.795] | 0.640 · 0.884 | 0.509 · 0.756 | 0.566 · 0.858 | 0.543 · 0.657 | 0.570 · 0.785 |
