# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.461 ± 0.068 | 0.431 ± 0.056 | 0.414 · 0.575 | 0.494 · 0.584 | 0.504 · 0.432 | 0.480 · 0.225 | 0.519 · 0.511 |
| **CNN + ECA, mean pool** | 0.520 ± 0.030 | 0.448 ± 0.048 | 0.486 · 0.587 | 0.504 · 0.555 | 0.446 · 0.357 | 0.495 · 0.266 | 0.488 · 0.445 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.512 ± 0.016 | 0.580 ± 0.013 | 0.558 · 0.784 | 0.484 · 0.611 | 0.464 · 0.553 | 0.500 · 0.477 | 0.490 · 0.472 |
| **CNN + ECA, mean pool** | 0.516 ± 0.018 | 0.571 ± 0.030 | 0.573 · 0.789 | 0.524 · 0.608 | 0.442 · 0.516 | 0.500 · 0.543 | 0.466 · 0.442 |
