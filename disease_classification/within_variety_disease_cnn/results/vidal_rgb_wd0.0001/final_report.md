# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.0001`.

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
| **CNN, attention pool** | 0.461 ± 0.040 | 0.092 ± 0.009 | 0.473 · 0.277 | 0.529 · 0.154 | 0.461 · 0.064 | 0.472 · 0.194 | 0.490 · 0.051 |
| **CNN, mean pool** | 0.440 ± 0.038 | 0.089 ± 0.008 | 0.490 · 0.205 | 0.486 · 0.147 | 0.494 · 0.106 | 0.493 · 0.203 | 0.535 · 0.051 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.530 ± 0.015 | 0.738 ± 0.017 | 0.586 · 0.838 | 0.600 · 0.796 | 0.500 · 0.845 | 0.531 · 0.616 | 0.601 · 0.789 |
| **CNN, mean pool** | 0.499 ± 0.012 | 0.734 ± 0.013 | 0.566 · 0.852 | 0.609 · 0.796 | 0.500 · 0.909 | 0.488 · 0.594 | 0.542 · 0.770 |
