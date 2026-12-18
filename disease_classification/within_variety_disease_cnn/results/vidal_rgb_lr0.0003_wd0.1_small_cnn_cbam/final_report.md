# Disease CNN: CNN + CBAM, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.484 ± 0.045 | 0.121 ± 0.032 | 0.504 · 0.186 | 0.526 · 0.278 | 0.445 · 0.055 | 0.506 · 0.234 | 0.500 · 0.057 |
| **CNN + CBAM, mean pool** | 0.460 ± 0.067 | 0.121 ± 0.015 | 0.500 · 0.148 | 0.448 · 0.143 | 0.455 · 0.056 | 0.505 · 0.231 | 0.500 · 0.058 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + CBAM, attention pool** | 0.535 ± 0.037 | 0.751 ± 0.029 | 0.596 · 0.836 | 0.610 · 0.800 | 0.540 · 0.904 | 0.513 · 0.617 | 0.539 · 0.765 |
| **CNN + CBAM, mean pool** | 0.539 ± 0.047 | 0.752 ± 0.017 | 0.566 · 0.845 | 0.638 · 0.805 | 0.547 · 0.918 | 0.513 · 0.621 | 0.559 · 0.777 |
