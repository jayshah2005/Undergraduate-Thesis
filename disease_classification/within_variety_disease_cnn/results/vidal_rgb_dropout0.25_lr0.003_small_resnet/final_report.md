# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet, attention pool** | 0.438 ± 0.032 | 0.098 ± 0.022 | 0.510 · 0.165 | 0.499 · 0.184 | 0.520 · 0.090 | 0.500 · 0.222 | 0.515 · 0.053 |
| **small ResNet, mean pool** | 0.427 ± 0.044 | 0.089 ± 0.009 | 0.473 · 0.245 | 0.512 · 0.145 | 0.477 · 0.115 | 0.496 · 0.182 | 0.475 · 0.084 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | 0.532 ± 0.012 | 0.753 ± 0.018 | 0.579 · 0.836 | 0.573 · 0.791 | 0.579 · 0.847 | 0.501 · 0.626 | 0.569 · 0.768 |
| **small ResNet, mean pool** | 0.497 ± 0.016 | 0.723 ± 0.012 | 0.540 · 0.830 | 0.621 · 0.779 | 0.508 · 0.864 | 0.483 · 0.602 | 0.542 · 0.770 |
