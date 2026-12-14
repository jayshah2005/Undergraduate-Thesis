# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.1`.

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
| **CNN, attention pool** | 0.499 [0.461, 0.539] | 0.432 [0.402, 0.484] | 0.371 · 0.509 | 0.519 · 0.568 | 0.500 · 0.541 | 0.613 · 0.405 | 0.500 · 0.460 |
| **CNN, mean pool** | 0.412 [0.367, 0.458] | 0.391 [0.369, 0.437] | 0.348 · 0.470 | 0.384 · 0.485 | 0.500 · 0.448 | 0.362 · 0.173 | 0.500 · 0.506 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.510 [0.468, 0.555] | 0.576 [0.533, 0.638] | 0.561 · 0.770 | 0.500 · 0.534 | 0.411 · 0.496 | 0.500 · 0.731 | 0.505 · 0.465 |
| **CNN, mean pool** | 0.542 [0.500, 0.586] | 0.614 [0.566, 0.681] | 0.585 · 0.775 | 0.500 · 0.587 | 0.388 · 0.500 | 0.580 · 0.718 | 0.546 · 0.525 |
