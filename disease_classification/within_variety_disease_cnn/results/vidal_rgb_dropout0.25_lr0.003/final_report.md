# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **CNN, attention pool** | 0.430 ± 0.033 | 0.087 ± 0.005 | 0.481 · 0.190 | 0.520 · 0.158 | 0.500 · 0.062 | 0.508 · 0.190 | 0.535 · 0.094 |
| **CNN, mean pool** | 0.450 ± 0.030 | 0.091 ± 0.012 | 0.527 · 0.283 | 0.520 · 0.135 | 0.500 · 0.061 | 0.504 · 0.163 | 0.540 · 0.103 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.525 ± 0.042 | 0.742 ± 0.018 | 0.554 · 0.848 | 0.578 · 0.788 | 0.581 · 0.924 | 0.495 · 0.617 | 0.570 · 0.775 |
| **CNN, mean pool** | 0.523 ± 0.032 | 0.741 ± 0.010 | 0.583 · 0.847 | 0.608 · 0.789 | 0.530 · 0.858 | 0.499 · 0.607 | 0.575 · 0.781 |
