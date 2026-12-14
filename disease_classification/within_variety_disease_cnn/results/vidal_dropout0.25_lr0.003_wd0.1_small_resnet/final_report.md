# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_resnet`.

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
| **small ResNet, attention pool** | 0.438 [0.391, 0.488] | 0.085 [0.078, 0.108] | 0.547 · 0.271 | 0.455 · 0.110 | 0.521 · 0.100 | 0.500 · 0.314 | 0.510 · 0.052 |
| **small ResNet, mean pool** | 0.448 [0.392, 0.514] | 0.093 [0.082, 0.124] | 0.560 · 0.367 | 0.394 · 0.115 | 0.638 · 0.106 | 0.500 · 0.198 | 0.656 · 0.146 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.487 [0.436, 0.536] | 0.726 [0.687, 0.770] | 0.572 · 0.840 | 0.500 · 0.757 | 0.469 · 0.850 | 0.450 · 0.589 | 0.582 · 0.765 |
| **small ResNet, mean pool** | 0.542 [0.494, 0.590] | 0.760 [0.713, 0.809] | 0.671 · 0.908 | 0.549 · 0.757 | 0.589 · 0.865 | 0.502 · 0.628 | 0.500 · 0.808 |
