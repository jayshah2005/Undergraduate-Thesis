# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_resnet`.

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
| **small ResNet, attention pool** | 0.450 [0.374, 0.523] | 0.129 [0.084, 0.213] | 0.508 · 0.318 | 0.352 · 0.103 | 0.500 · 0.072 | 0.500 · 0.237 | 0.604 · 0.542 |
| **small ResNet, mean pool** | 0.440 [0.369, 0.513] | 0.103 [0.089, 0.139] | 0.463 · 0.377 | 0.409 · 0.111 | 0.596 · 0.088 | 0.551 · 0.241 | 0.510 · 0.085 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.523 [0.473, 0.572] | 0.731 [0.687, 0.777] | 0.618 · 0.890 | 0.536 · 0.749 | 0.554 · 0.865 | 0.508 · 0.585 | 0.557 · 0.768 |
| **small ResNet, mean pool** | 0.523 [0.469, 0.575] | 0.750 [0.711, 0.795] | 0.627 · 0.876 | 0.580 · 0.747 | 0.554 · 0.869 | 0.467 · 0.614 | 0.528 · 0.775 |
