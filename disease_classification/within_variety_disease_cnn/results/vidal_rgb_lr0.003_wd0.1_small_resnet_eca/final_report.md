# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet + ECA, attention pool** | 0.433 ± 0.044 | 0.091 ± 0.009 | 0.451 · 0.232 | 0.494 · 0.171 | 0.500 · 0.087 | 0.513 · 0.233 | 0.492 · 0.044 |
| **small ResNet + ECA, mean pool** | 0.472 ± 0.066 | 0.112 ± 0.029 | 0.487 · 0.280 | 0.527 · 0.172 | 0.500 · 0.093 | 0.489 · 0.258 | 0.498 · 0.045 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.502 ± 0.021 | 0.725 ± 0.010 | 0.575 · 0.834 | 0.606 · 0.792 | 0.500 · 0.874 | 0.464 · 0.593 | 0.570 · 0.771 |
| **small ResNet + ECA, mean pool** | 0.520 ± 0.046 | 0.744 ± 0.023 | 0.566 · 0.832 | 0.576 · 0.766 | 0.556 · 0.913 | 0.486 · 0.610 | 0.585 · 0.784 |
