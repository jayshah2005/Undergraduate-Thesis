# Disease CNN: CNN + CBAM, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **CNN + CBAM, attention pool** | 0.472 ± 0.054 | 0.124 ± 0.034 | 0.475 · 0.152 | 0.458 · 0.128 | 0.506 · 0.063 | 0.537 · 0.262 | 0.527 · 0.055 |
| **CNN + CBAM, mean pool** | 0.473 ± 0.048 | 0.108 ± 0.018 | 0.462 · 0.184 | 0.495 · 0.189 | 0.413 · 0.061 | 0.504 · 0.199 | 0.500 · 0.052 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + CBAM, attention pool** | 0.531 ± 0.024 | 0.745 ± 0.026 | 0.590 · 0.840 | 0.574 · 0.785 | 0.547 · 0.912 | 0.525 · 0.641 | 0.570 · 0.768 |
| **CNN + CBAM, mean pool** | 0.539 ± 0.044 | 0.752 ± 0.029 | 0.611 · 0.851 | 0.583 · 0.787 | 0.584 · 0.920 | 0.493 · 0.615 | 0.560 · 0.779 |
