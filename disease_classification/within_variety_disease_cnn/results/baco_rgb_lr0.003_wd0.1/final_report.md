# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1`.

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
| **CNN, attention pool** | 0.524 [0.497, 0.551] | 0.429 [0.407, 0.473] | 0.410 · 0.469 | 0.497 · 0.503 | 0.500 · 0.301 | 0.487 · 0.156 | 0.500 · 0.457 |
| **CNN, mean pool** | 0.565 [0.541, 0.590] | 0.460 [0.439, 0.506] | 0.500 · 0.479 | 0.503 · 0.544 | 0.500 · 0.408 | 0.412 · 0.196 | 0.500 · 0.431 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.513 [0.470, 0.558] | 0.584 [0.542, 0.647] | 0.589 · 0.760 | 0.500 · 0.646 | 0.418 · 0.503 | 0.500 · 0.683 | 0.481 · 0.487 |
| **CNN, mean pool** | 0.487 [0.438, 0.539] | 0.588 [0.546, 0.649] | 0.545 · 0.775 | 0.394 · 0.478 | 0.414 · 0.491 | 0.500 · 0.729 | 0.482 · 0.448 |
