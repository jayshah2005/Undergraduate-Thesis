# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.0001`.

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
| **CNN, attention pool** | 0.533 [0.502, 0.565] | 0.432 [0.409, 0.479] | 0.470 · 0.469 | 0.515 · 0.497 | 0.500 · 0.306 | 0.487 · 0.164 | 0.500 · 0.500 |
| **CNN, mean pool** | 0.545 [0.513, 0.578] | 0.467 [0.440, 0.519] | 0.500 · 0.525 | 0.442 · 0.487 | 0.500 · 0.398 | 0.388 · 0.149 | 0.500 · 0.474 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.517 [0.470, 0.561] | 0.583 [0.538, 0.648] | 0.665 · 0.786 | 0.500 · 0.645 | 0.392 · 0.501 | 0.500 · 0.684 | 0.478 · 0.480 |
| **CNN, mean pool** | 0.524 [0.482, 0.571] | 0.597 [0.554, 0.661] | 0.589 · 0.777 | 0.500 · 0.489 | 0.434 · 0.496 | 0.580 · 0.711 | 0.466 · 0.446 |
