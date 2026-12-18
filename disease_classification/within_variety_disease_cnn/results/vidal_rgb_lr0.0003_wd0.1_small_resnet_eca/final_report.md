# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.469 ± 0.016 | 0.111 ± 0.039 | 0.505 · 0.181 | 0.483 · 0.150 | 0.523 · 0.067 | 0.517 · 0.219 | 0.500 · 0.059 |
| **small ResNet + ECA, mean pool** | 0.464 ± 0.041 | 0.105 ± 0.021 | 0.511 · 0.178 | 0.509 · 0.167 | 0.506 · 0.106 | 0.508 · 0.162 | 0.506 · 0.052 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.506 ± 0.020 | 0.731 ± 0.009 | 0.571 · 0.832 | 0.641 · 0.792 | 0.500 · 0.874 | 0.494 · 0.600 | 0.515 · 0.770 |
| **small ResNet + ECA, mean pool** | 0.512 ± 0.009 | 0.728 ± 0.015 | 0.571 · 0.828 | 0.600 · 0.770 | 0.500 · 0.863 | 0.511 · 0.605 | 0.552 · 0.785 |
