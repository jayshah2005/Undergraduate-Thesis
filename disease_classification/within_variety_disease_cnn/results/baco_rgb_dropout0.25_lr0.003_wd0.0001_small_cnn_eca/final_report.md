# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.480 ± 0.061 | 0.444 ± 0.052 | 0.418 · 0.588 | 0.494 · 0.583 | 0.524 · 0.447 | 0.490 · 0.257 | 0.500 · 0.512 |
| **CNN + ECA, mean pool** | 0.528 ± 0.025 | 0.450 ± 0.048 | 0.482 · 0.551 | 0.504 · 0.557 | 0.474 · 0.435 | 0.503 · 0.254 | 0.478 · 0.445 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.515 ± 0.015 | 0.576 ± 0.023 | 0.564 · 0.781 | 0.487 · 0.610 | 0.454 · 0.509 | 0.500 · 0.473 | 0.505 · 0.480 |
| **CNN + ECA, mean pool** | 0.509 ± 0.013 | 0.566 ± 0.026 | 0.550 · 0.784 | 0.515 · 0.608 | 0.432 · 0.515 | 0.500 · 0.540 | 0.463 · 0.459 |
