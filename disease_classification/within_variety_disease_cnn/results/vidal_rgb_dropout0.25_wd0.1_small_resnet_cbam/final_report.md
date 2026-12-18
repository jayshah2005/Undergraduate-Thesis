# Disease CNN: small ResNet + CBAM, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.450 ± 0.064 | 0.114 ± 0.043 | 0.458 · 0.191 | 0.486 · 0.147 | 0.484 · 0.161 | 0.518 · 0.281 | 0.519 · 0.055 |
| **small ResNet + CBAM, mean pool** | 0.474 ± 0.026 | 0.092 ± 0.004 | 0.500 · 0.278 | 0.477 · 0.151 | 0.500 · 0.068 | 0.477 · 0.189 | 0.500 · 0.053 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + CBAM, attention pool** | 0.512 ± 0.017 | 0.734 ± 0.014 | 0.604 · 0.850 | 0.625 · 0.801 | 0.500 · 0.857 | 0.507 · 0.618 | 0.523 · 0.783 |
| **small ResNet + CBAM, mean pool** | 0.517 ± 0.021 | 0.727 ± 0.016 | 0.577 · 0.846 | 0.647 · 0.786 | 0.505 · 0.876 | 0.500 · 0.613 | 0.545 · 0.780 |
