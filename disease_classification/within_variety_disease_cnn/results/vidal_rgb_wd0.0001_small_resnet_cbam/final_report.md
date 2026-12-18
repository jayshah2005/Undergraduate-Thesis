# Disease CNN: small ResNet + CBAM, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.0001_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet + CBAM, attention pool** | 0.469 ± 0.043 | 0.114 ± 0.020 | 0.494 · 0.241 | 0.506 · 0.156 | 0.511 · 0.113 | 0.498 · 0.184 | 0.500 · 0.048 |
| **small ResNet + CBAM, mean pool** | 0.478 ± 0.026 | 0.099 ± 0.011 | 0.532 · 0.218 | 0.484 · 0.145 | 0.511 · 0.061 | 0.492 · 0.177 | 0.500 · 0.050 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + CBAM, attention pool** | 0.520 ± 0.015 | 0.726 ± 0.012 | 0.577 · 0.848 | 0.646 · 0.790 | 0.500 · 0.853 | 0.523 · 0.628 | 0.549 · 0.765 |
| **small ResNet + CBAM, mean pool** | 0.510 ± 0.023 | 0.730 ± 0.018 | 0.560 · 0.848 | 0.612 · 0.796 | 0.500 · 0.870 | 0.514 · 0.632 | 0.557 · 0.729 |
