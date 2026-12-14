# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.482 [0.422, 0.546] | 0.118 [0.093, 0.209] | 0.500 · 0.397 | 0.455 · 0.162 | 0.691 · 0.128 | 0.562 · 0.300 | 0.500 · 0.095 |
| **small ResNet + ECA, mean pool** | 0.478 [0.402, 0.559] | 0.101 [0.086, 0.161] | 0.575 · 0.196 | 0.583 · 0.153 | 0.574 · 0.119 | 0.562 · 0.338 | 0.500 · 0.067 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.528 [0.480, 0.575] | 0.714 [0.684, 0.759] | 0.643 · 0.879 | 0.556 · 0.691 | 0.512 · 0.867 | 0.549 · 0.660 | 0.554 · 0.766 |
| **small ResNet + ECA, mean pool** | 0.539 [0.485, 0.593] | 0.717 [0.681, 0.767] | 0.667 · 0.890 | 0.592 · 0.710 | 0.481 · 0.865 | 0.553 · 0.631 | 0.557 · 0.743 |
