# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.1`.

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
| **CNN, attention pool** | 0.578 [0.550, 0.604] | 0.465 [0.444, 0.511] | 0.472 · 0.478 | 0.473 · 0.541 | 0.500 · 0.518 | 0.500 · 0.236 | 0.500 · 0.488 |
| **CNN, mean pool** | 0.525 [0.486, 0.566] | 0.459 [0.437, 0.506] | 0.401 · 0.481 | 0.496 · 0.591 | 0.500 · 0.385 | 0.500 · 0.299 | 0.500 · 0.480 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.501 [0.460, 0.546] | 0.575 [0.535, 0.634] | 0.502 · 0.762 | 0.500 · 0.572 | 0.460 · 0.513 | 0.500 · 0.452 | 0.460 · 0.452 |
| **CNN, mean pool** | 0.524 [0.481, 0.571] | 0.580 [0.537, 0.644] | 0.573 · 0.795 | 0.500 · 0.603 | 0.437 · 0.484 | 0.580 · 0.740 | 0.460 · 0.436 |
