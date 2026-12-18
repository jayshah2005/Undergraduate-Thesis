# Disease CNN: CNN + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN + CBAM, attention pool** | 0.537 ± 0.013 | 0.538 ± 0.033 | 0.433 · 0.506 | 0.515 · 0.683 | 0.487 · 0.635 | 0.503 · 0.272 | 0.521 · 0.520 |
| **CNN + CBAM, mean pool** | 0.557 ± 0.021 | 0.552 ± 0.028 | 0.467 · 0.525 | 0.509 · 0.673 | 0.510 · 0.665 | 0.508 · 0.289 | 0.524 · 0.500 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + CBAM, attention pool** | 0.580 ± 0.017 | 0.498 ± 0.024 | 0.561 · 0.699 | 0.510 · 0.514 | 0.735 · 0.736 | 0.503 · 0.495 | 0.517 · 0.259 |
| **CNN + CBAM, mean pool** | 0.582 ± 0.032 | 0.463 ± 0.024 | 0.519 · 0.681 | 0.533 · 0.491 | 0.747 · 0.717 | 0.531 · 0.515 | 0.565 · 0.277 |
