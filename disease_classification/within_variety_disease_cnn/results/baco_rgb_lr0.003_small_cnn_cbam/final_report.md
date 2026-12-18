# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.533 ± 0.042 | 0.471 ± 0.029 | 0.451 · 0.531 | 0.485 · 0.573 | 0.454 · 0.373 | 0.483 · 0.202 | 0.506 · 0.496 |
| **CNN + CBAM, mean pool** | 0.500 ± 0.096 | 0.439 ± 0.047 | 0.460 · 0.566 | 0.510 · 0.536 | 0.502 · 0.575 | 0.448 · 0.198 | 0.454 · 0.456 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.514 ± 0.012 | 0.591 ± 0.013 | 0.537 · 0.785 | 0.500 · 0.605 | 0.451 · 0.538 | 0.476 · 0.540 | 0.496 · 0.493 |
| **CNN + CBAM, mean pool** | 0.524 ± 0.013 | 0.596 ± 0.024 | 0.565 · 0.769 | 0.500 · 0.605 | 0.451 · 0.524 | 0.504 · 0.585 | 0.498 · 0.476 |
