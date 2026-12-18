# Disease CNN: CNN + ECA, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.441 ± 0.053 | 0.093 ± 0.009 | 0.522 · 0.265 | 0.480 · 0.174 | 0.500 · 0.054 | 0.470 · 0.182 | 0.517 · 0.064 |
| **CNN + ECA, mean pool** | 0.468 ± 0.054 | 0.119 ± 0.030 | 0.519 · 0.209 | 0.483 · 0.184 | 0.500 · 0.057 | 0.496 · 0.186 | 0.500 · 0.047 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + ECA, attention pool** | 0.521 ± 0.022 | 0.735 ± 0.013 | 0.589 · 0.837 | 0.595 · 0.788 | 0.529 · 0.889 | 0.510 · 0.620 | 0.568 · 0.778 |
| **CNN + ECA, mean pool** | 0.505 ± 0.010 | 0.739 ± 0.014 | 0.586 · 0.835 | 0.611 · 0.792 | 0.500 · 0.900 | 0.492 · 0.608 | 0.542 · 0.778 |
