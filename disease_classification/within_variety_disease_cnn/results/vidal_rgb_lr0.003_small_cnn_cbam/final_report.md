# Disease CNN: CNN + CBAM, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.447 ± 0.040 | 0.091 ± 0.008 | 0.484 · 0.245 | 0.512 · 0.160 | 0.492 · 0.069 | 0.492 · 0.178 | 0.531 · 0.058 |
| **CNN + CBAM, mean pool** | 0.445 ± 0.046 | 0.095 ± 0.015 | 0.488 · 0.205 | 0.471 · 0.163 | 0.504 · 0.082 | 0.474 · 0.187 | 0.527 · 0.056 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + CBAM, attention pool** | 0.537 ± 0.032 | 0.734 ± 0.008 | 0.604 · 0.838 | 0.604 · 0.759 | 0.577 · 0.895 | 0.507 · 0.621 | 0.557 · 0.765 |
| **CNN + CBAM, mean pool** | 0.519 ± 0.020 | 0.736 ± 0.031 | 0.593 · 0.841 | 0.582 · 0.800 | 0.560 · 0.894 | 0.499 · 0.630 | 0.550 · 0.756 |
