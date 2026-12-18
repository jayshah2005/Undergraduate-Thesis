# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.471 ± 0.048 | 0.421 ± 0.020 | 0.480 · 0.602 | 0.490 · 0.545 | 0.526 · 0.500 | 0.420 · 0.199 | 0.496 · 0.402 |
| **CNN + CBAM, mean pool** | 0.474 ± 0.062 | 0.436 ± 0.055 | 0.509 · 0.616 | 0.482 · 0.553 | 0.511 · 0.496 | 0.497 · 0.280 | 0.491 · 0.441 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.503 ± 0.023 | 0.572 ± 0.035 | 0.557 · 0.774 | 0.499 · 0.636 | 0.419 · 0.496 | 0.500 · 0.573 | 0.448 · 0.473 |
| **CNN + CBAM, mean pool** | 0.501 ± 0.020 | 0.562 ± 0.028 | 0.547 · 0.762 | 0.494 · 0.617 | 0.438 · 0.512 | 0.480 · 0.529 | 0.457 · 0.446 |
