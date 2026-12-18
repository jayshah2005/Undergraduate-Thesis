# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.446 ± 0.027 | 0.093 ± 0.011 | 0.494 · 0.180 | 0.470 · 0.145 | 0.478 · 0.074 | 0.508 · 0.230 | 0.527 · 0.061 |
| **small ResNet + ECA, mean pool** | 0.453 ± 0.021 | 0.104 ± 0.024 | 0.503 · 0.211 | 0.528 · 0.186 | 0.500 · 0.133 | 0.491 · 0.187 | 0.490 · 0.046 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.496 ± 0.012 | 0.735 ± 0.005 | 0.564 · 0.815 | 0.569 · 0.795 | 0.505 · 0.859 | 0.494 · 0.609 | 0.547 · 0.771 |
| **small ResNet + ECA, mean pool** | 0.509 ± 0.020 | 0.734 ± 0.008 | 0.561 · 0.837 | 0.608 · 0.782 | 0.505 · 0.874 | 0.497 · 0.614 | 0.564 · 0.796 |
