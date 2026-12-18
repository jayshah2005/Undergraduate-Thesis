# Disease CNN: CNN + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_small_cnn_cbam`.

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
| **CNN + CBAM, attention pool** | 0.543 ± 0.013 | 0.537 ± 0.030 | 0.474 · 0.479 | 0.519 · 0.672 | 0.509 · 0.660 | 0.488 · 0.271 | 0.540 · 0.483 |
| **CNN + CBAM, mean pool** | 0.544 ± 0.038 | 0.530 ± 0.029 | 0.472 · 0.477 | 0.532 · 0.726 | 0.460 · 0.644 | 0.485 · 0.229 | 0.517 · 0.478 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + CBAM, attention pool** | 0.588 ± 0.035 | 0.492 ± 0.039 | 0.540 · 0.693 | 0.535 · 0.533 | 0.658 · 0.625 | 0.544 · 0.501 | 0.542 · 0.288 |
| **CNN + CBAM, mean pool** | 0.572 ± 0.054 | 0.460 ± 0.032 | 0.546 · 0.697 | 0.523 · 0.498 | 0.671 · 0.603 | 0.529 · 0.490 | 0.543 · 0.270 |
