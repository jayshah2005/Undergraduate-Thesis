# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25`.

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
| **CNN, attention pool** | 0.440 ± 0.050 | 0.090 ± 0.010 | 0.493 · 0.156 | 0.440 · 0.144 | 0.500 · 0.075 | 0.501 · 0.204 | 0.523 · 0.051 |
| **CNN, mean pool** | 0.435 ± 0.058 | 0.087 ± 0.009 | 0.500 · 0.190 | 0.448 · 0.144 | 0.574 · 0.155 | 0.486 · 0.194 | 0.519 · 0.062 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.517 ± 0.025 | 0.730 ± 0.009 | 0.577 · 0.845 | 0.609 · 0.795 | 0.500 · 0.848 | 0.519 · 0.617 | 0.582 · 0.777 |
| **CNN, mean pool** | 0.513 ± 0.007 | 0.747 ± 0.010 | 0.577 · 0.840 | 0.635 · 0.789 | 0.500 · 0.913 | 0.484 · 0.606 | 0.550 · 0.786 |
