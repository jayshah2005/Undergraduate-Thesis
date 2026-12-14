# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_wd0.1`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **CNN, attention pool** | 0.433 [0.390, 0.485] | 0.092 [0.086, 0.130] | 0.399 · 0.111 | 0.443 · 0.126 | 0.500 · 0.109 | 0.500 · 0.155 | 0.500 · 0.036 |
| **CNN, mean pool** | 0.402 [0.386, 0.418] | 0.084 [0.080, 0.099] | 0.500 · 0.301 | 0.443 · 0.120 | 0.511 · 0.083 | 0.500 · 0.229 | 0.625 · 0.064 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.520 [0.467, 0.573] | 0.740 [0.703, 0.779] | 0.564 · 0.844 | 0.648 · 0.802 | 0.500 · 0.938 | 0.495 · 0.612 | 0.585 · 0.788 |
| **CNN, mean pool** | 0.528 [0.474, 0.583] | 0.744 [0.703, 0.786] | 0.564 · 0.841 | 0.672 · 0.792 | 0.500 · 0.902 | 0.489 · 0.600 | 0.598 · 0.780 |
