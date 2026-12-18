# Disease CNN: CNN + CBAM, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.485 ± 0.047 | 0.104 ± 0.012 | 0.500 · 0.240 | 0.499 · 0.141 | 0.543 · 0.070 | 0.529 · 0.234 | 0.500 · 0.062 |
| **CNN + CBAM, mean pool** | 0.482 ± 0.049 | 0.102 ± 0.018 | 0.464 · 0.154 | 0.486 · 0.139 | 0.475 · 0.065 | 0.520 · 0.241 | 0.500 · 0.050 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + CBAM, attention pool** | 0.522 ± 0.029 | 0.735 ± 0.013 | 0.569 · 0.836 | 0.591 · 0.773 | 0.535 · 0.906 | 0.502 · 0.629 | 0.557 · 0.766 |
| **CNN + CBAM, mean pool** | 0.532 ± 0.032 | 0.741 ± 0.021 | 0.576 · 0.840 | 0.611 · 0.759 | 0.572 · 0.906 | 0.502 · 0.615 | 0.546 · 0.766 |
