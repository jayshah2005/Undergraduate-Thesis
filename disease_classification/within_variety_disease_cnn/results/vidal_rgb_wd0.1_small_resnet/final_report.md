# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.1_small_resnet`.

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
| **small ResNet, attention pool** | 0.400 [0.350, 0.445] | 0.084 [0.081, 0.098] | 0.404 · 0.397 | 0.443 · 0.125 | 0.500 · 0.066 | 0.500 · 0.166 | 0.583 · 0.048 |
| **small ResNet, mean pool** | 0.430 [0.402, 0.458] | 0.087 [0.085, 0.101] | 0.535 · 0.276 | 0.500 · 0.114 | 0.500 · 0.059 | 0.500 · 0.173 | 0.344 · 0.038 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | 0.490 [0.443, 0.538] | 0.734 [0.693, 0.773] | 0.522 · 0.825 | 0.583 · 0.773 | 0.524 · 0.906 | 0.495 · 0.609 | 0.544 · 0.784 |
| **small ResNet, mean pool** | 0.515 [0.465, 0.564] | 0.737 [0.695, 0.778] | 0.577 · 0.834 | 0.660 · 0.785 | 0.500 · 0.937 | 0.530 · 0.629 | 0.513 · 0.773 |
