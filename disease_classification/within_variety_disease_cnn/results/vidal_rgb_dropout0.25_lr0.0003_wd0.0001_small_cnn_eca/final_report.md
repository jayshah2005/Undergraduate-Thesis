# Disease CNN: CNN + ECA, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.0003_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.471 ± 0.037 | 0.110 ± 0.025 | 0.500 · 0.143 | 0.532 · 0.217 | 0.500 · 0.060 | 0.492 · 0.188 | 0.500 · 0.059 |
| **CNN + ECA, mean pool** | 0.448 ± 0.047 | 0.095 ± 0.014 | 0.500 · 0.220 | 0.460 · 0.154 | 0.500 · 0.076 | 0.493 · 0.183 | 0.502 · 0.049 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + ECA, attention pool** | 0.513 ± 0.006 | 0.735 ± 0.014 | 0.588 · 0.834 | 0.609 · 0.787 | 0.500 · 0.916 | 0.492 · 0.592 | 0.534 · 0.779 |
| **CNN + ECA, mean pool** | 0.514 ± 0.014 | 0.738 ± 0.018 | 0.575 · 0.834 | 0.638 · 0.792 | 0.512 · 0.924 | 0.476 · 0.590 | 0.543 · 0.745 |
