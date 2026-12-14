# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_wd0.1`.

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
| **CNN, attention pool** | 0.421 [0.386, 0.454] | 0.342 [0.332, 0.363] | 0.523 · 0.642 | 0.500 · 0.505 | 0.464 · 0.334 | 0.438 · 0.162 | 0.500 · 0.390 |
| **CNN, mean pool** | 0.400 [0.366, 0.433] | 0.338 [0.319, 0.381] | 0.365 · 0.470 | 0.500 · 0.545 | 0.500 · 0.329 | 0.475 · 0.193 | 0.502 · 0.466 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.517 [0.473, 0.565] | 0.591 [0.545, 0.656] | 0.573 · 0.769 | 0.500 · 0.628 | 0.388 · 0.476 | 0.520 · 0.757 | 0.518 · 0.509 |
| **CNN, mean pool** | 0.534 [0.487, 0.581] | 0.592 [0.544, 0.659] | 0.585 · 0.774 | 0.500 · 0.561 | 0.407 · 0.480 | 0.620 · 0.757 | 0.473 · 0.496 |
