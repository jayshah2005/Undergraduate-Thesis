# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.462 ± 0.062 | 0.411 ± 0.067 | 0.497 · 0.597 | 0.500 · 0.580 | 0.496 · 0.363 | 0.500 · 0.158 | 0.497 · 0.395 |
| **CNN + ECA, mean pool** | 0.443 ± 0.039 | 0.382 ± 0.028 | 0.500 · 0.641 | 0.476 · 0.551 | 0.440 · 0.398 | 0.500 · 0.213 | 0.507 · 0.499 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.501 ± 0.017 | 0.576 ± 0.019 | 0.590 · 0.795 | 0.492 · 0.667 | 0.402 · 0.498 | 0.500 · 0.553 | 0.435 · 0.448 |
| **CNN + ECA, mean pool** | 0.517 ± 0.011 | 0.593 ± 0.033 | 0.581 · 0.776 | 0.499 · 0.624 | 0.429 · 0.493 | 0.560 · 0.710 | 0.457 · 0.450 |
