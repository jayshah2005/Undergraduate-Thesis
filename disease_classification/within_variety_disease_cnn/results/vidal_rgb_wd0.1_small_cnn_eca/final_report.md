# Disease CNN: CNN + ECA, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.1_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **CNN + ECA, attention pool** | 0.482 ± 0.039 | 0.107 ± 0.025 | 0.524 · 0.185 | 0.464 · 0.152 | 0.500 · 0.065 | 0.507 · 0.295 | 0.500 · 0.046 |
| **CNN + ECA, mean pool** | 0.479 ± 0.053 | 0.101 ± 0.006 | 0.488 · 0.182 | 0.455 · 0.133 | 0.515 · 0.089 | 0.515 · 0.186 | 0.500 · 0.048 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + ECA, attention pool** | 0.526 ± 0.035 | 0.736 ± 0.014 | 0.583 · 0.848 | 0.640 · 0.788 | 0.515 · 0.896 | 0.500 · 0.618 | 0.566 · 0.777 |
| **CNN + ECA, mean pool** | 0.511 ± 0.015 | 0.740 ± 0.011 | 0.588 · 0.844 | 0.596 · 0.790 | 0.505 · 0.880 | 0.488 · 0.602 | 0.569 · 0.770 |
