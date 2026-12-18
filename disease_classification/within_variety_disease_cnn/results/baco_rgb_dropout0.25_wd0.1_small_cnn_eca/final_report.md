# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.1_small_cnn_eca`.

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
| **CNN + ECA, attention pool** | 0.483 ± 0.053 | 0.426 ± 0.042 | 0.468 · 0.560 | 0.489 · 0.601 | 0.509 · 0.401 | 0.485 · 0.194 | 0.506 · 0.410 |
| **CNN + ECA, mean pool** | 0.483 ± 0.025 | 0.411 ± 0.032 | 0.508 · 0.649 | 0.499 · 0.573 | 0.473 · 0.444 | 0.470 · 0.198 | 0.492 · 0.461 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.498 ± 0.013 | 0.587 ± 0.010 | 0.545 · 0.783 | 0.487 · 0.615 | 0.412 · 0.512 | 0.500 · 0.596 | 0.467 · 0.445 |
| **CNN + ECA, mean pool** | 0.517 ± 0.012 | 0.601 ± 0.016 | 0.605 · 0.792 | 0.500 · 0.612 | 0.426 · 0.519 | 0.520 · 0.596 | 0.466 · 0.443 |
