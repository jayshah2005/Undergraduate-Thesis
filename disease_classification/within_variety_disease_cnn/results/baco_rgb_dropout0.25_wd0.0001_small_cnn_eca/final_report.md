# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.482 ± 0.069 | 0.429 ± 0.056 | 0.477 · 0.559 | 0.475 · 0.584 | 0.463 · 0.351 | 0.463 · 0.179 | 0.511 · 0.426 |
| **CNN + ECA, mean pool** | 0.498 ± 0.035 | 0.425 ± 0.032 | 0.511 · 0.647 | 0.499 · 0.574 | 0.484 · 0.424 | 0.520 · 0.260 | 0.486 · 0.471 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.505 ± 0.008 | 0.579 ± 0.018 | 0.551 · 0.786 | 0.487 · 0.616 | 0.437 · 0.511 | 0.500 · 0.598 | 0.471 · 0.437 |
| **CNN + ECA, mean pool** | 0.514 ± 0.018 | 0.589 ± 0.019 | 0.604 · 0.783 | 0.500 · 0.612 | 0.421 · 0.506 | 0.520 · 0.591 | 0.459 · 0.458 |
