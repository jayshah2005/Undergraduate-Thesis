# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet, attention pool** | 0.417 [0.363, 0.479] | 0.085 [0.080, 0.099] | 0.537 · 0.203 | 0.504 · 0.126 | 0.500 · 0.092 | 0.488 · 0.210 | 0.427 · 0.056 |
| **small ResNet, mean pool** | 0.423 [0.361, 0.496] | 0.081 [0.078, 0.094] | 0.585 · 0.175 | 0.481 · 0.162 | 0.500 · 0.060 | 0.500 · 0.180 | 0.396 · 0.048 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | 0.513 [0.462, 0.565] | 0.732 [0.689, 0.773] | 0.577 · 0.823 | 0.620 · 0.775 | 0.500 · 0.954 | 0.495 · 0.594 | 0.570 · 0.786 |
| **small ResNet, mean pool** | 0.508 [0.461, 0.552] | 0.723 [0.681, 0.767] | 0.564 · 0.831 | 0.675 · 0.800 | 0.500 · 0.838 | 0.512 · 0.608 | 0.500 · 0.748 |
