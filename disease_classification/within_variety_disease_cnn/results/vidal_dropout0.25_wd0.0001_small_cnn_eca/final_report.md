# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.441 [0.390, 0.491] | 0.092 [0.088, 0.111] | 0.716 · 0.372 | 0.466 · 0.121 | 0.511 · 0.128 | 0.488 · 0.302 | 0.500 · 0.035 |
| **CNN + ECA, mean pool** | 0.403 [0.368, 0.451] | 0.094 [0.088, 0.118] | 0.478 · 0.153 | 0.443 · 0.109 | 0.638 · 0.148 | 0.500 · 0.393 | 0.500 · 0.084 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.482 [0.432, 0.526] | 0.724 [0.689, 0.772] | 0.614 · 0.886 | 0.528 · 0.734 | 0.469 · 0.860 | 0.495 · 0.622 | 0.499 · 0.814 |
| **CNN + ECA, mean pool** | 0.529 [0.483, 0.573] | 0.718 [0.687, 0.763] | 0.645 · 0.887 | 0.528 · 0.731 | 0.469 · 0.858 | 0.601 · 0.672 | 0.586 · 0.753 |
