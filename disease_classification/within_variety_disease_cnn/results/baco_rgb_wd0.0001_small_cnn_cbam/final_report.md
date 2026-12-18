# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.0001_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.462 ± 0.059 | 0.402 ± 0.028 | 0.449 · 0.576 | 0.482 · 0.530 | 0.497 · 0.456 | 0.455 · 0.208 | 0.466 · 0.388 |
| **CNN + CBAM, mean pool** | 0.529 ± 0.060 | 0.455 ± 0.029 | 0.508 · 0.606 | 0.477 · 0.551 | 0.544 · 0.548 | 0.463 · 0.194 | 0.502 · 0.437 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.517 ± 0.015 | 0.587 ± 0.010 | 0.554 · 0.785 | 0.506 · 0.604 | 0.431 · 0.526 | 0.536 · 0.612 | 0.463 · 0.438 |
| **CNN + CBAM, mean pool** | 0.527 ± 0.027 | 0.597 ± 0.025 | 0.612 · 0.755 | 0.494 · 0.618 | 0.443 · 0.519 | 0.556 · 0.610 | 0.437 · 0.442 |
