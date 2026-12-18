# Disease CNN: small ResNet + CBAM, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.481 ± 0.021 | 0.117 ± 0.049 | 0.500 · 0.237 | 0.498 · 0.171 | 0.539 · 0.110 | 0.497 · 0.212 | 0.500 · 0.077 |
| **small ResNet + CBAM, mean pool** | 0.475 ± 0.022 | 0.118 ± 0.038 | 0.500 · 0.314 | 0.488 · 0.170 | 0.454 · 0.061 | 0.467 · 0.165 | 0.500 · 0.057 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + CBAM, attention pool** | 0.507 ± 0.023 | 0.726 ± 0.021 | 0.593 · 0.848 | 0.603 · 0.776 | 0.500 · 0.855 | 0.511 · 0.634 | 0.532 · 0.720 |
| **small ResNet + CBAM, mean pool** | 0.514 ± 0.021 | 0.737 ± 0.020 | 0.579 · 0.850 | 0.620 · 0.810 | 0.500 · 0.864 | 0.499 · 0.629 | 0.553 · 0.752 |
