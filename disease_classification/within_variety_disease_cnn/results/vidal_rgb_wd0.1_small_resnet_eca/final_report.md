# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.477 ± 0.056 | 0.131 ± 0.056 | 0.475 · 0.237 | 0.494 · 0.166 | 0.500 · 0.058 | 0.561 · 0.255 | 0.565 · 0.075 |
| **small ResNet + ECA, mean pool** | 0.460 ± 0.051 | 0.100 ± 0.015 | 0.496 · 0.284 | 0.509 · 0.197 | 0.506 · 0.132 | 0.511 · 0.178 | 0.533 · 0.052 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.492 ± 0.021 | 0.726 ± 0.017 | 0.582 · 0.834 | 0.584 · 0.784 | 0.500 · 0.840 | 0.468 · 0.588 | 0.535 · 0.771 |
| **small ResNet + ECA, mean pool** | 0.494 ± 0.012 | 0.723 ± 0.013 | 0.557 · 0.834 | 0.562 · 0.747 | 0.500 · 0.877 | 0.504 · 0.606 | 0.554 · 0.756 |
