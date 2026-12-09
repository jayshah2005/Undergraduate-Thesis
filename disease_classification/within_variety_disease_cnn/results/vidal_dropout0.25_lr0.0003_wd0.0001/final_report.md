# Disease CNN: CNN, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN, attention pool** | 0.358 [0.293, 0.424] | 0.093 [0.076, 0.161] | 0.337 · 0.132 | 0.451 · 0.141 | 0.376 · 0.059 | 0.562 · 0.417 | 0.500 · 0.190 |
| **CNN, mean pool** | 0.439 [0.383, 0.491] | 0.101 [0.093, 0.137] | 0.553 · 0.229 | 0.466 · 0.135 | 0.638 · 0.126 | 0.500 · 0.214 | 0.500 · 0.094 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN, attention pool** | 0.468 [0.423, 0.508] | 0.716 [0.684, 0.762] | 0.599 · 0.880 | 0.497 · 0.719 | 0.500 · 0.857 | 0.450 · 0.622 | 0.484 · 0.765 |
| **CNN, mean pool** | 0.486 [0.448, 0.522] | 0.696 [0.673, 0.735] | 0.645 · 0.884 | 0.500 · 0.705 | 0.500 · 0.844 | 0.456 · 0.641 | 0.543 · 0.734 |
