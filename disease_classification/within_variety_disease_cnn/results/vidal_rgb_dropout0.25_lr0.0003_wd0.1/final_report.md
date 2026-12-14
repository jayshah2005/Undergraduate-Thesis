# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.0003_wd0.1`.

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
| **CNN, attention pool** | 0.490 [0.447, 0.537] | 0.108 [0.085, 0.207] | 0.500 · 0.119 | 0.462 · 0.211 | 0.500 · 0.047 | 0.500 · 0.178 | 0.500 · 0.044 |
| **CNN, mean pool** | 0.475 [0.430, 0.522] | 0.084 [0.079, 0.099] | 0.500 · 0.151 | 0.568 · 0.183 | 0.500 · 0.054 | 0.500 · 0.167 | 0.500 · 0.047 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.500 [0.448, 0.553] | 0.743 [0.702, 0.784] | 0.577 · 0.836 | 0.641 · 0.795 | 0.500 · 0.915 | 0.461 · 0.590 | 0.496 · 0.794 |
| **CNN, mean pool** | 0.498 [0.446, 0.550] | 0.723 [0.683, 0.765] | 0.564 · 0.835 | 0.594 · 0.798 | 0.500 · 0.936 | 0.454 · 0.584 | 0.573 · 0.786 |
