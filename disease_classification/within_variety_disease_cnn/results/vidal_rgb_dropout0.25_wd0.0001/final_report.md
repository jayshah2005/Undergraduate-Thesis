# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_wd0.0001`.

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
| **CNN, attention pool** | 0.410 [0.379, 0.440] | 0.086 [0.082, 0.117] | 0.488 · 0.141 | 0.443 · 0.122 | 0.500 · 0.106 | 0.500 · 0.161 | 0.521 · 0.066 |
| **CNN, mean pool** | 0.397 [0.382, 0.413] | 0.088 [0.084, 0.106] | 0.500 · 0.315 | 0.466 · 0.120 | 0.500 · 0.183 | 0.476 · 0.203 | 0.615 · 0.060 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.518 [0.465, 0.571] | 0.738 [0.701, 0.777] | 0.564 · 0.846 | 0.648 · 0.793 | 0.500 · 0.941 | 0.495 · 0.613 | 0.570 · 0.787 |
| **CNN, mean pool** | 0.521 [0.471, 0.575] | 0.751 [0.709, 0.791] | 0.564 · 0.843 | 0.648 · 0.791 | 0.500 · 0.903 | 0.512 · 0.590 | 0.569 · 0.781 |
