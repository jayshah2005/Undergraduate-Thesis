# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.455 ± 0.038 | 0.430 ± 0.029 | 0.463 · 0.571 | 0.500 · 0.603 | 0.475 · 0.363 | 0.508 · 0.170 | 0.514 · 0.448 |
| **CNN + ECA, mean pool** | 0.452 ± 0.030 | 0.380 ± 0.033 | 0.502 · 0.602 | 0.500 · 0.570 | 0.461 · 0.460 | 0.500 · 0.186 | 0.511 · 0.483 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.502 ± 0.025 | 0.587 ± 0.026 | 0.583 · 0.787 | 0.510 · 0.622 | 0.380 · 0.501 | 0.536 · 0.645 | 0.425 · 0.445 |
| **CNN + ECA, mean pool** | 0.515 ± 0.011 | 0.587 ± 0.027 | 0.589 · 0.798 | 0.490 · 0.642 | 0.426 · 0.490 | 0.536 · 0.698 | 0.482 · 0.444 |
