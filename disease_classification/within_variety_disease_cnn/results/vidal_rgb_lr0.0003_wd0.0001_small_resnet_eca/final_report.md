# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.471 ± 0.020 | 0.103 ± 0.023 | 0.505 · 0.176 | 0.485 · 0.150 | 0.523 · 0.068 | 0.520 · 0.187 | 0.500 · 0.059 |
| **small ResNet + ECA, mean pool** | 0.475 ± 0.043 | 0.121 ± 0.028 | 0.520 · 0.184 | 0.526 · 0.181 | 0.506 · 0.106 | 0.480 · 0.172 | 0.500 · 0.053 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.502 ± 0.018 | 0.728 ± 0.010 | 0.571 · 0.832 | 0.633 · 0.790 | 0.500 · 0.873 | 0.494 · 0.598 | 0.515 · 0.770 |
| **small ResNet + ECA, mean pool** | 0.506 ± 0.010 | 0.723 ± 0.012 | 0.571 · 0.828 | 0.606 · 0.772 | 0.500 · 0.862 | 0.487 · 0.585 | 0.546 · 0.786 |
