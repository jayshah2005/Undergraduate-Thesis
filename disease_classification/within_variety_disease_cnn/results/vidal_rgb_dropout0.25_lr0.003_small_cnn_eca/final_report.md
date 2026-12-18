# Disease CNN: CNN + ECA, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.436 ± 0.038 | 0.090 ± 0.007 | 0.507 · 0.269 | 0.460 · 0.155 | 0.488 · 0.071 | 0.493 · 0.176 | 0.506 · 0.098 |
| **CNN + ECA, mean pool** | 0.442 ± 0.015 | 0.094 ± 0.008 | 0.492 · 0.220 | 0.489 · 0.147 | 0.500 · 0.075 | 0.481 · 0.170 | 0.531 · 0.065 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + ECA, attention pool** | 0.514 ± 0.045 | 0.737 ± 0.016 | 0.599 · 0.840 | 0.572 · 0.795 | 0.531 · 0.910 | 0.513 · 0.631 | 0.538 · 0.777 |
| **CNN + ECA, mean pool** | 0.515 ± 0.007 | 0.734 ± 0.006 | 0.607 · 0.846 | 0.588 · 0.783 | 0.500 · 0.834 | 0.496 · 0.607 | 0.585 · 0.766 |
