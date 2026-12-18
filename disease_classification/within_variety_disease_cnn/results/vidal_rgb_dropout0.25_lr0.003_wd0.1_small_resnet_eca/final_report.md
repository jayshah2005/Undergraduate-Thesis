# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.1_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.436 ± 0.034 | 0.088 ± 0.011 | 0.503 · 0.178 | 0.452 · 0.173 | 0.503 · 0.073 | 0.501 · 0.237 | 0.494 · 0.059 |
| **small ResNet + ECA, mean pool** | 0.443 ± 0.050 | 0.099 ± 0.016 | 0.461 · 0.201 | 0.522 · 0.166 | 0.500 · 0.136 | 0.493 · 0.172 | 0.494 · 0.047 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.504 ± 0.012 | 0.735 ± 0.009 | 0.575 · 0.823 | 0.601 · 0.808 | 0.505 · 0.858 | 0.501 · 0.609 | 0.541 · 0.773 |
| **small ResNet + ECA, mean pool** | 0.518 ± 0.016 | 0.739 ± 0.010 | 0.568 · 0.831 | 0.622 · 0.792 | 0.505 · 0.875 | 0.510 · 0.609 | 0.567 · 0.790 |
