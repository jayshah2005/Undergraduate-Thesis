# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003`.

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
| **CNN, attention pool** | 0.472 ± 0.040 | 0.098 ± 0.017 | 0.461 · 0.187 | 0.504 · 0.161 | 0.500 · 0.086 | 0.481 · 0.211 | 0.500 · 0.042 |
| **CNN, mean pool** | 0.445 ± 0.035 | 0.115 ± 0.044 | 0.500 · 0.194 | 0.466 · 0.197 | 0.492 · 0.059 | 0.482 · 0.200 | 0.500 · 0.048 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.520 ± 0.028 | 0.731 ± 0.015 | 0.550 · 0.834 | 0.631 · 0.802 | 0.500 · 0.832 | 0.496 · 0.598 | 0.567 · 0.776 |
| **CNN, mean pool** | 0.509 ± 0.011 | 0.736 ± 0.014 | 0.564 · 0.849 | 0.609 · 0.801 | 0.500 · 0.871 | 0.489 · 0.594 | 0.553 · 0.793 |
