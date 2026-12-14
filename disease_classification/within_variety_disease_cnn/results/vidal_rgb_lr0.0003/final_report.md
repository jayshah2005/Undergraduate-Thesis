# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003`.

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
| **CNN, attention pool** | 0.486 [0.458, 0.529] | 0.090 [0.086, 0.105] | 0.500 · 0.147 | 0.458 · 0.136 | 0.500 · 0.057 | 0.500 · 0.218 | 0.500 · 0.043 |
| **CNN, mean pool** | 0.460 [0.417, 0.507] | 0.083 [0.077, 0.100] | 0.500 · 0.124 | 0.508 · 0.185 | 0.500 · 0.059 | 0.500 · 0.160 | 0.500 · 0.045 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.498 [0.444, 0.553] | 0.739 [0.698, 0.783] | 0.550 · 0.841 | 0.609 · 0.799 | 0.500 · 0.856 | 0.478 · 0.596 | 0.525 · 0.810 |
| **CNN, mean pool** | 0.504 [0.450, 0.558] | 0.747 [0.705, 0.788] | 0.564 · 0.850 | 0.594 · 0.799 | 0.500 · 0.932 | 0.478 · 0.600 | 0.555 · 0.795 |
