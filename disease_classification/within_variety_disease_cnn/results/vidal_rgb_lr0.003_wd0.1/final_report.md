# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.1`.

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
| **CNN, attention pool** | 0.402 [0.351, 0.447] | 0.082 [0.080, 0.098] | 0.404 · 0.144 | 0.466 · 0.157 | 0.500 · 0.046 | 0.500 · 0.271 | 0.573 · 0.071 |
| **CNN, mean pool** | 0.442 [0.389, 0.487] | 0.085 [0.083, 0.097] | 0.452 · 0.418 | 0.477 · 0.135 | 0.521 · 0.047 | 0.500 · 0.165 | 0.500 · 0.048 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.498 [0.451, 0.547] | 0.736 [0.698, 0.776] | 0.564 · 0.842 | 0.580 · 0.794 | 0.524 · 0.875 | 0.478 · 0.608 | 0.558 · 0.771 |
| **CNN, mean pool** | 0.502 [0.449, 0.554] | 0.742 [0.702, 0.781] | 0.564 · 0.852 | 0.592 · 0.796 | 0.500 · 0.932 | 0.512 · 0.593 | 0.539 · 0.787 |
