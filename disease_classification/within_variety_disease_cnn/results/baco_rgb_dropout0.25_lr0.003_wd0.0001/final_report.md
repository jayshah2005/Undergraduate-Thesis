# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN, attention pool** | 0.556 [0.546, 0.567] | 0.463 [0.443, 0.507] | 0.524 · 0.458 | 0.500 · 0.658 | 0.500 · 0.436 | 0.487 · 0.155 | 0.500 · 0.497 |
| **CNN, mean pool** | 0.511 [0.472, 0.552] | 0.447 [0.423, 0.497] | 0.380 · 0.467 | 0.471 · 0.578 | 0.500 · 0.375 | 0.500 · 0.172 | 0.500 · 0.509 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.524 [0.483, 0.567] | 0.577 [0.536, 0.638] | 0.576 · 0.764 | 0.500 · 0.573 | 0.460 · 0.512 | 0.500 · 0.713 | 0.503 · 0.479 |
| **CNN, mean pool** | 0.516 [0.471, 0.564] | 0.580 [0.536, 0.645] | 0.641 · 0.800 | 0.500 · 0.597 | 0.365 · 0.494 | 0.580 · 0.739 | 0.470 · 0.421 |
