# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003`.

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
| **CNN, attention pool** | 0.539 [0.517, 0.561] | 0.468 [0.448, 0.512] | 0.468 · 0.485 | 0.500 · 0.651 | 0.500 · 0.344 | 0.500 · 0.149 | 0.500 · 0.495 |
| **CNN, mean pool** | 0.512 [0.479, 0.548] | 0.449 [0.425, 0.496] | 0.380 · 0.468 | 0.531 · 0.573 | 0.500 · 0.432 | 0.500 · 0.169 | 0.500 · 0.496 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.519 [0.481, 0.562] | 0.567 [0.530, 0.623] | 0.561 · 0.766 | 0.500 · 0.572 | 0.486 · 0.503 | 0.520 · 0.713 | 0.466 · 0.453 |
| **CNN, mean pool** | 0.524 [0.479, 0.570] | 0.586 [0.542, 0.651] | 0.557 · 0.793 | 0.500 · 0.597 | 0.437 · 0.478 | 0.580 · 0.734 | 0.482 · 0.446 |
