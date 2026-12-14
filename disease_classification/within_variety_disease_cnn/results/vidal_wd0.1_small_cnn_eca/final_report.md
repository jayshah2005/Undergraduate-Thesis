# Disease CNN: CNN + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.442 [0.389, 0.498] | 0.189 [0.109, 0.316] | 0.586 · 0.389 | 0.466 · 0.241 | 0.543 · 0.103 | 0.500 · 0.288 | 0.604 · 0.667 |
| **CNN + ECA, mean pool** | 0.428 [0.365, 0.501] | 0.095 [0.085, 0.137] | 0.445 · 0.170 | 0.496 · 0.114 | 0.511 · 0.264 | 0.500 · 0.227 | 0.667 · 0.306 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + ECA, attention pool** | 0.509 [0.463, 0.555] | 0.718 [0.681, 0.769] | 0.656 · 0.884 | 0.524 · 0.730 | 0.481 · 0.858 | 0.532 · 0.578 | 0.513 · 0.774 |
| **CNN + ECA, mean pool** | 0.524 [0.477, 0.570] | 0.742 [0.706, 0.791] | 0.656 · 0.894 | 0.509 · 0.735 | 0.481 · 0.861 | 0.539 · 0.647 | 0.570 · 0.777 |
