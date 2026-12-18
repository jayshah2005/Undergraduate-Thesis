# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.457 ± 0.036 | 0.405 ± 0.024 | 0.449 · 0.557 | 0.500 · 0.604 | 0.459 · 0.343 | 0.458 · 0.184 | 0.509 · 0.429 |
| **CNN + ECA, mean pool** | 0.492 ± 0.025 | 0.434 ± 0.039 | 0.508 · 0.648 | 0.478 · 0.582 | 0.505 · 0.455 | 0.445 · 0.213 | 0.502 · 0.490 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.505 ± 0.017 | 0.582 ± 0.010 | 0.551 · 0.786 | 0.491 · 0.616 | 0.413 · 0.503 | 0.500 · 0.601 | 0.485 · 0.448 |
| **CNN + ECA, mean pool** | 0.508 ± 0.009 | 0.583 ± 0.017 | 0.592 · 0.780 | 0.500 · 0.612 | 0.404 · 0.493 | 0.520 · 0.595 | 0.482 · 0.462 |
