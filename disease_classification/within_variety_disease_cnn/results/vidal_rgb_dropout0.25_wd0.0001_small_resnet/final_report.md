# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.423 [0.363, 0.491] | 0.085 [0.081, 0.100] | 0.561 · 0.286 | 0.485 · 0.189 | 0.500 · 0.061 | 0.500 · 0.173 | 0.562 · 0.048 |
| **small ResNet, mean pool** | 0.419 [0.351, 0.488] | 0.081 [0.077, 0.095] | 0.424 · 0.187 | 0.602 · 0.181 | 0.500 · 0.051 | 0.452 · 0.159 | 0.562 · 0.056 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | 0.513 [0.461, 0.569] | 0.731 [0.689, 0.772] | 0.564 · 0.836 | 0.616 · 0.784 | 0.512 · 0.865 | 0.523 · 0.616 | 0.555 · 0.773 |
| **small ResNet, mean pool** | 0.485 [0.440, 0.527] | 0.741 [0.706, 0.776] | 0.577 · 0.842 | 0.580 · 0.795 | 0.500 · 0.945 | 0.478 · 0.603 | 0.514 · 0.784 |
