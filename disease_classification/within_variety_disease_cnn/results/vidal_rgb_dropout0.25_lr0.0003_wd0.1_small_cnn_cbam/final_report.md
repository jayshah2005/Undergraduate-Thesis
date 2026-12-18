# Disease CNN: CNN + CBAM, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.0003_wd0.1_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.469 ± 0.043 | 0.107 ± 0.022 | 0.500 · 0.219 | 0.429 · 0.151 | 0.449 · 0.058 | 0.556 · 0.225 | 0.500 · 0.055 |
| **CNN + CBAM, mean pool** | 0.450 ± 0.054 | 0.113 ± 0.038 | 0.500 · 0.171 | 0.471 · 0.146 | 0.455 · 0.062 | 0.496 · 0.221 | 0.500 · 0.059 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + CBAM, attention pool** | 0.531 ± 0.028 | 0.741 ± 0.019 | 0.577 · 0.835 | 0.586 · 0.771 | 0.536 · 0.911 | 0.506 · 0.612 | 0.567 · 0.754 |
| **CNN + CBAM, mean pool** | 0.519 ± 0.031 | 0.748 ± 0.022 | 0.571 · 0.838 | 0.602 · 0.820 | 0.529 · 0.904 | 0.487 · 0.605 | 0.548 · 0.767 |
