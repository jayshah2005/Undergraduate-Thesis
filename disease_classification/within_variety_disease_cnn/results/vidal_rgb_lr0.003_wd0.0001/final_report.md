# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.0001`.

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
| **CNN, attention pool** | 0.420 [0.368, 0.465] | 0.079 [0.078, 0.090] | 0.427 · 0.142 | 0.489 · 0.123 | 0.500 · 0.046 | 0.500 · 0.176 | 0.615 · 0.052 |
| **CNN, mean pool** | 0.426 [0.383, 0.454] | 0.087 [0.084, 0.104] | 0.452 · 0.418 | 0.500 · 0.141 | 0.500 · 0.171 | 0.500 · 0.152 | 0.583 · 0.069 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.516 [0.463, 0.570] | 0.737 [0.699, 0.778] | 0.564 · 0.842 | 0.620 · 0.789 | 0.524 · 0.875 | 0.512 · 0.610 | 0.555 · 0.778 |
| **CNN, mean pool** | 0.505 [0.452, 0.559] | 0.742 [0.703, 0.782] | 0.577 · 0.857 | 0.620 · 0.797 | 0.500 · 0.932 | 0.489 · 0.601 | 0.539 · 0.783 |
