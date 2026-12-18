# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.485 ± 0.069 | 0.120 ± 0.045 | 0.475 · 0.239 | 0.505 · 0.160 | 0.517 · 0.061 | 0.566 · 0.248 | 0.573 · 0.078 |
| **small ResNet + ECA, mean pool** | 0.456 ± 0.026 | 0.093 ± 0.015 | 0.508 · 0.229 | 0.540 · 0.224 | 0.506 · 0.129 | 0.525 · 0.179 | 0.513 · 0.049 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.493 ± 0.007 | 0.726 ± 0.009 | 0.564 · 0.822 | 0.585 · 0.784 | 0.500 · 0.841 | 0.480 · 0.603 | 0.550 · 0.774 |
| **small ResNet + ECA, mean pool** | 0.501 ± 0.016 | 0.735 ± 0.005 | 0.565 · 0.837 | 0.603 · 0.787 | 0.500 · 0.878 | 0.501 · 0.616 | 0.547 · 0.778 |
