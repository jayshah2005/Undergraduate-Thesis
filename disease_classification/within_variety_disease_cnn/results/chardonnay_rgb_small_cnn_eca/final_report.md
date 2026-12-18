# Disease CNN: CNN + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN + ECA, attention pool** | 0.534 ± 0.021 | 0.527 ± 0.026 | 0.487 · 0.491 | 0.485 · 0.712 | 0.522 · 0.696 | 0.535 · 0.279 | 0.521 · 0.510 |
| **CNN + ECA, mean pool** | 0.538 ± 0.015 | 0.530 ± 0.027 | 0.465 · 0.507 | 0.485 · 0.656 | 0.516 · 0.693 | 0.515 · 0.296 | 0.529 · 0.522 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + ECA, attention pool** | 0.595 ± 0.015 | 0.487 ± 0.011 | 0.524 · 0.676 | 0.537 · 0.515 | 0.708 · 0.727 | 0.546 · 0.548 | 0.530 · 0.281 |
| **CNN + ECA, mean pool** | 0.578 ± 0.026 | 0.484 ± 0.012 | 0.524 · 0.678 | 0.532 · 0.509 | 0.680 · 0.628 | 0.517 · 0.538 | 0.537 · 0.279 |
