# Disease CNN: small ResNet + CBAM, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.476 ± 0.058 | 0.097 ± 0.012 | 0.472 · 0.196 | 0.508 · 0.140 | 0.500 · 0.070 | 0.498 · 0.201 | 0.500 · 0.051 |
| **small ResNet + CBAM, mean pool** | 0.470 ± 0.031 | 0.102 ± 0.020 | 0.519 · 0.197 | 0.507 · 0.179 | 0.500 · 0.066 | 0.496 · 0.174 | 0.504 · 0.050 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + CBAM, attention pool** | 0.518 ± 0.016 | 0.738 ± 0.005 | 0.579 · 0.854 | 0.606 · 0.804 | 0.512 · 0.872 | 0.518 · 0.624 | 0.559 · 0.777 |
| **small ResNet + CBAM, mean pool** | 0.515 ± 0.028 | 0.741 ± 0.014 | 0.577 · 0.843 | 0.605 · 0.789 | 0.502 · 0.914 | 0.508 · 0.617 | 0.571 · 0.777 |
