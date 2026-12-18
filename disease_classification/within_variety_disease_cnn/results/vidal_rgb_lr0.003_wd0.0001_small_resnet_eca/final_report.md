# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.442 ± 0.048 | 0.094 ± 0.014 | 0.505 · 0.245 | 0.486 · 0.176 | 0.500 · 0.084 | 0.520 · 0.248 | 0.492 · 0.043 |
| **small ResNet + ECA, mean pool** | 0.469 ± 0.052 | 0.105 ± 0.020 | 0.544 · 0.246 | 0.483 · 0.131 | 0.500 · 0.099 | 0.474 · 0.252 | 0.490 · 0.039 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.520 ± 0.021 | 0.735 ± 0.009 | 0.588 · 0.837 | 0.594 · 0.800 | 0.500 · 0.874 | 0.508 · 0.612 | 0.583 · 0.764 |
| **small ResNet + ECA, mean pool** | 0.516 ± 0.040 | 0.743 ± 0.020 | 0.563 · 0.830 | 0.580 · 0.771 | 0.536 · 0.900 | 0.485 · 0.604 | 0.588 · 0.790 |
