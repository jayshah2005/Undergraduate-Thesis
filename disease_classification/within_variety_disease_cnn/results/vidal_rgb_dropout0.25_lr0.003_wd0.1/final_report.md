# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.1`.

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
| **CNN, attention pool** | 0.445 [0.380, 0.507] | 0.079 [0.077, 0.089] | 0.635 · 0.193 | 0.492 · 0.156 | 0.500 · 0.047 | 0.500 · 0.207 | 0.552 · 0.051 |
| **CNN, mean pool** | 0.428 [0.384, 0.456] | 0.085 [0.082, 0.097] | 0.452 · 0.409 | 0.500 · 0.131 | 0.500 · 0.053 | 0.500 · 0.158 | 0.594 · 0.047 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.547 [0.495, 0.600] | 0.745 [0.708, 0.786] | 0.577 · 0.849 | 0.568 · 0.790 | 0.683 · 0.932 | 0.502 · 0.611 | 0.570 · 0.775 |
| **CNN, mean pool** | 0.511 [0.458, 0.562] | 0.751 [0.710, 0.790] | 0.564 · 0.848 | 0.620 · 0.786 | 0.500 · 0.923 | 0.495 · 0.593 | 0.570 · 0.781 |
