# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.1_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + ECA, attention pool** | 0.410 [0.345, 0.482] | 0.084 [0.078, 0.104] | 0.515 · 0.187 | 0.360 · 0.106 | 0.585 · 0.059 | 0.500 · 0.265 | 0.573 · 0.559 |
| **CNN + ECA, mean pool** | 0.387 [0.330, 0.453] | 0.091 [0.080, 0.138] | 0.432 · 0.149 | 0.364 · 0.114 | 0.638 · 0.143 | 0.500 · 0.265 | 0.500 · 0.556 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.484 [0.440, 0.526] | 0.718 [0.689, 0.760] | 0.669 · 0.897 | 0.500 · 0.712 | 0.469 · 0.862 | 0.480 · 0.597 | 0.468 · 0.816 |
| **CNN + ECA, mean pool** | 0.479 [0.436, 0.520] | 0.723 [0.692, 0.770] | 0.640 · 0.882 | 0.500 · 0.729 | 0.469 · 0.860 | 0.474 · 0.659 | 0.484 · 0.753 |
