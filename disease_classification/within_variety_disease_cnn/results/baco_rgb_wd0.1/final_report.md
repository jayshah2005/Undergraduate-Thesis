# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.1`.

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
| **CNN, attention pool** | 0.421 [0.387, 0.459] | 0.417 [0.393, 0.466] | 0.378 · 0.470 | 0.500 · 0.498 | 0.500 · 0.333 | 0.325 · 0.289 | 0.500 · 0.489 |
| **CNN, mean pool** | 0.446 [0.400, 0.494] | 0.418 [0.390, 0.469] | 0.387 · 0.497 | 0.381 · 0.537 | 0.500 · 0.322 | 0.387 · 0.162 | 0.500 · 0.495 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.514 [0.465, 0.567] | 0.599 [0.555, 0.662] | 0.620 · 0.772 | 0.469 · 0.615 | 0.388 · 0.509 | 0.500 · 0.756 | 0.503 · 0.476 |
| **CNN, mean pool** | 0.542 [0.498, 0.589] | 0.593 [0.547, 0.660] | 0.616 · 0.778 | 0.500 · 0.462 | 0.392 · 0.477 | 0.580 · 0.715 | 0.535 · 0.507 |
