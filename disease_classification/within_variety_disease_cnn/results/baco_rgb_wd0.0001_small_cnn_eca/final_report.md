# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.0001_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.471 ± 0.087 | 0.441 ± 0.090 | 0.484 · 0.578 | 0.497 · 0.587 | 0.454 · 0.353 | 0.472 · 0.220 | 0.474 · 0.436 |
| **CNN + ECA, mean pool** | 0.454 ± 0.037 | 0.413 ± 0.040 | 0.480 · 0.629 | 0.502 · 0.581 | 0.463 · 0.342 | 0.503 · 0.264 | 0.503 · 0.488 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.510 ± 0.019 | 0.591 ± 0.020 | 0.582 · 0.793 | 0.486 · 0.634 | 0.412 · 0.514 | 0.500 · 0.564 | 0.486 · 0.452 |
| **CNN + ECA, mean pool** | 0.511 ± 0.022 | 0.591 ± 0.025 | 0.608 · 0.796 | 0.513 · 0.625 | 0.381 · 0.496 | 0.528 · 0.571 | 0.463 · 0.454 |
