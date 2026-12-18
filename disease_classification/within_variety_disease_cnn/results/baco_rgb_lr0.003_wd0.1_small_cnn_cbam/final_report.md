# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN + CBAM, attention pool** | 0.542 ± 0.048 | 0.489 ± 0.057 | 0.499 · 0.643 | 0.511 · 0.560 | 0.505 · 0.413 | 0.460 · 0.207 | 0.499 · 0.424 |
| **CNN + CBAM, mean pool** | 0.507 ± 0.057 | 0.450 ± 0.043 | 0.408 · 0.550 | 0.448 · 0.537 | 0.512 · 0.601 | 0.472 · 0.190 | 0.543 · 0.469 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.523 ± 0.018 | 0.603 ± 0.016 | 0.565 · 0.792 | 0.487 · 0.619 | 0.490 · 0.539 | 0.548 · 0.628 | 0.454 · 0.447 |
| **CNN + CBAM, mean pool** | 0.517 ± 0.021 | 0.574 ± 0.027 | 0.580 · 0.772 | 0.512 · 0.598 | 0.467 · 0.525 | 0.504 · 0.554 | 0.461 · 0.434 |
