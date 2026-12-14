# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.0001`.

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
| **CNN, attention pool** | 0.500 [0.470, 0.532] | 0.433 [0.399, 0.483] | 0.408 · 0.512 | 0.500 · 0.576 | 0.500 · 0.538 | 0.463 · 0.183 | 0.500 · 0.546 |
| **CNN, mean pool** | 0.400 [0.367, 0.435] | 0.394 [0.371, 0.441] | 0.331 · 0.477 | 0.519 · 0.495 | 0.500 · 0.411 | 0.375 · 0.157 | 0.500 · 0.508 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.505 [0.463, 0.549] | 0.564 [0.523, 0.627] | 0.561 · 0.770 | 0.500 · 0.533 | 0.388 · 0.482 | 0.500 · 0.723 | 0.505 · 0.457 |
| **CNN, mean pool** | 0.535 [0.490, 0.584] | 0.617 [0.568, 0.686] | 0.573 · 0.793 | 0.500 · 0.647 | 0.365 · 0.487 | 0.600 · 0.729 | 0.529 · 0.531 |
