# Disease CNN: CNN + CBAM, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.427 ± 0.050 | 0.095 ± 0.012 | 0.475 · 0.262 | 0.492 · 0.145 | 0.513 · 0.060 | 0.487 · 0.219 | 0.502 · 0.080 |
| **CNN + CBAM, mean pool** | 0.461 ± 0.015 | 0.101 ± 0.018 | 0.482 · 0.203 | 0.480 · 0.138 | 0.511 · 0.085 | 0.521 · 0.222 | 0.521 · 0.048 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + CBAM, attention pool** | 0.540 ± 0.030 | 0.752 ± 0.013 | 0.590 · 0.846 | 0.599 · 0.800 | 0.562 · 0.902 | 0.496 · 0.612 | 0.548 · 0.773 |
| **CNN + CBAM, mean pool** | 0.550 ± 0.037 | 0.748 ± 0.015 | 0.590 · 0.848 | 0.625 · 0.781 | 0.611 · 0.899 | 0.505 · 0.625 | 0.570 · 0.776 |
