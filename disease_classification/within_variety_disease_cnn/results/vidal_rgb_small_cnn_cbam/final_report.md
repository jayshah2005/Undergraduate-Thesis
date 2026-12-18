# Disease CNN: CNN + CBAM, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.481 ± 0.056 | 0.119 ± 0.043 | 0.488 · 0.181 | 0.485 · 0.143 | 0.502 · 0.064 | 0.520 · 0.234 | 0.500 · 0.054 |
| **CNN + CBAM, mean pool** | 0.464 ± 0.048 | 0.114 ± 0.030 | 0.472 · 0.160 | 0.470 · 0.159 | 0.476 · 0.061 | 0.491 · 0.203 | 0.500 · 0.050 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + CBAM, attention pool** | 0.525 ± 0.028 | 0.748 ± 0.020 | 0.588 · 0.854 | 0.567 · 0.796 | 0.500 · 0.929 | 0.530 · 0.619 | 0.590 · 0.777 |
| **CNN + CBAM, mean pool** | 0.540 ± 0.031 | 0.757 ± 0.015 | 0.595 · 0.841 | 0.586 · 0.789 | 0.598 · 0.922 | 0.494 · 0.618 | 0.550 · 0.780 |
