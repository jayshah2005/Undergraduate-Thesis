# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.0001`.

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
| **CNN, attention pool** | 0.385 [0.339, 0.442] | 0.079 [0.077, 0.091] | 0.478 · 0.123 | 0.447 · 0.157 | 0.500 · 0.047 | 0.500 · 0.161 | 0.531 · 0.062 |
| **CNN, mean pool** | 0.437 [0.409, 0.467] | 0.087 [0.085, 0.100] | 0.523 · 0.404 | 0.489 · 0.116 | 0.500 · 0.056 | 0.500 · 0.139 | 0.396 · 0.044 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.537 [0.485, 0.587] | 0.738 [0.699, 0.780] | 0.564 · 0.846 | 0.524 · 0.782 | 0.683 · 0.934 | 0.512 · 0.617 | 0.585 · 0.773 |
| **CNN, mean pool** | 0.505 [0.453, 0.557] | 0.753 [0.713, 0.793] | 0.564 · 0.855 | 0.589 · 0.790 | 0.500 · 0.921 | 0.478 · 0.592 | 0.585 · 0.787 |
