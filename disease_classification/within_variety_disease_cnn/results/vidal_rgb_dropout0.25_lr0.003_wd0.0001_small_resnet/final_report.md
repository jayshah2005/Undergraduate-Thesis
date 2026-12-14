# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: in progress (17 of 25 fold files so far)
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet, attention pool** | 0.448 [0.405, 0.499] | 0.105 [0.082, 0.206] | 0.500 · 0.186 | 0.542 · 0.220 | 0.500 · 0.060 | 0.500 · 0.356 | 0.552 · 0.061 |
| **small ResNet, mean pool** | 0.427 [0.377, 0.470] | 0.089 [0.084, 0.109] | 0.462 · 0.226 | 0.466 · 0.123 | 0.500 · 0.076 | 0.500 · 0.182 | 0.635 · 0.073 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | in progress (17 fold files, 5 of 5 folds) |  |  |  |  |  |  |
| **small ResNet, mean pool** | 0.508 [0.458, 0.557] | 0.731 [0.693, 0.770] | 0.590 · 0.830 | 0.608 · 0.779 | 0.500 · 0.887 | 0.489 · 0.600 | 0.572 · 0.777 |
