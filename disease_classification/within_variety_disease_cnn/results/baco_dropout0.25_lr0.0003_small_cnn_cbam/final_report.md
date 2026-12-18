# Disease CNN: CNN + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **CNN + CBAM, attention pool** | 0.548 ± 0.071 | 0.499 ± 0.041 | 0.494 · 0.618 | 0.481 · 0.588 | 0.484 · 0.556 | 0.513 · 0.231 | 0.508 · 0.485 |
| **CNN + CBAM, mean pool** | 0.592 ± 0.038 | 0.498 ± 0.036 | 0.519 · 0.608 | 0.507 · 0.571 | 0.515 · 0.476 | 0.505 · 0.217 | 0.525 · 0.444 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **CNN + CBAM, attention pool** | 0.505 ± 0.027 | 0.556 ± 0.029 | 0.509 · 0.715 | 0.482 · 0.635 | 0.466 · 0.551 | 0.512 · 0.573 | 0.481 · 0.499 |
| **CNN + CBAM, mean pool** | 0.491 ± 0.037 | 0.528 ± 0.016 | 0.498 · 0.690 | 0.501 · 0.590 | 0.495 · 0.550 | 0.496 · 0.559 | 0.453 · 0.456 |
