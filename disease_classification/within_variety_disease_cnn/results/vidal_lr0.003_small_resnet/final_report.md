# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet`.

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
| **small ResNet, attention pool** | 0.426 [0.377, 0.480] | 0.086 [0.080, 0.107] | 0.488 · 0.243 | 0.477 · 0.097 | 0.564 · 0.077 | 0.500 · 0.312 | 0.625 · 0.583 |
| **small ResNet, mean pool** | 0.474 [0.397, 0.552] | 0.095 [0.086, 0.121] | 0.482 · 0.144 | 0.443 · 0.105 | 0.574 · 0.107 | 0.488 · 0.165 | 0.646 · 0.122 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.500 [0.451, 0.547] | 0.735 [0.692, 0.779] | 0.645 · 0.872 | 0.500 · 0.839 | 0.554 · 0.850 | 0.502 · 0.626 | 0.480 · 0.785 |
| **small ResNet, mean pool** | 0.524 [0.471, 0.575] | 0.726 [0.690, 0.775] | 0.612 · 0.882 | 0.528 · 0.720 | 0.542 · 0.853 | 0.450 · 0.607 | 0.614 · 0.792 |
