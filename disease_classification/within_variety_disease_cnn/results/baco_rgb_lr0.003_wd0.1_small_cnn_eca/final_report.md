# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.487 ± 0.060 | 0.435 ± 0.047 | 0.469 · 0.648 | 0.496 · 0.573 | 0.541 · 0.580 | 0.463 · 0.190 | 0.472 · 0.422 |
| **CNN + ECA, mean pool** | 0.512 ± 0.034 | 0.447 ± 0.031 | 0.501 · 0.566 | 0.479 · 0.540 | 0.496 · 0.482 | 0.530 · 0.250 | 0.487 · 0.445 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.517 ± 0.022 | 0.593 ± 0.012 | 0.563 · 0.793 | 0.516 · 0.595 | 0.454 · 0.532 | 0.500 · 0.557 | 0.465 · 0.438 |
| **CNN + ECA, mean pool** | 0.528 ± 0.028 | 0.598 ± 0.017 | 0.581 · 0.794 | 0.519 · 0.626 | 0.416 · 0.517 | 0.528 · 0.561 | 0.500 · 0.497 |
