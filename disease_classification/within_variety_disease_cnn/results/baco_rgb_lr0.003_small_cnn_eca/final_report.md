# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN + ECA, attention pool** | 0.467 ± 0.082 | 0.419 ± 0.056 | 0.504 · 0.666 | 0.459 · 0.528 | 0.418 · 0.424 | 0.443 · 0.179 | 0.474 · 0.390 |
| **CNN + ECA, mean pool** | 0.481 ± 0.024 | 0.423 ± 0.033 | 0.488 · 0.559 | 0.488 · 0.551 | 0.504 · 0.454 | 0.445 · 0.248 | 0.501 · 0.453 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.517 ± 0.020 | 0.591 ± 0.015 | 0.557 · 0.791 | 0.516 · 0.596 | 0.467 · 0.524 | 0.500 · 0.553 | 0.463 · 0.433 |
| **CNN + ECA, mean pool** | 0.513 ± 0.021 | 0.591 ± 0.031 | 0.549 · 0.793 | 0.496 · 0.623 | 0.429 · 0.514 | 0.532 · 0.561 | 0.500 · 0.476 |
