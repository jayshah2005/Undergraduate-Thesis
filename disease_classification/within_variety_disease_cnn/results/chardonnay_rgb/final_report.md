# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] | 0.470 [0.400, 0.541] | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN, attention pool** | 0.573 [0.528, 0.617] | 0.540 [0.499, 0.603] | 0.569 [0.524, 0.612] | 0.470 · 0.509 | 0.614 · 0.758 | 0.500 · 0.664 | 0.500 · 0.273 | 0.603 · 0.528 |
| **CNN, mean pool** | 0.551 [0.510, 0.594] | 0.563 [0.517, 0.624] | 0.578 [0.530, 0.627] | 0.445 · 0.587 | 0.599 · 0.744 | 0.500 · 0.664 | 0.487 · 0.276 | 0.523 · 0.551 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.656 [0.589, 0.722] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.587 [0.531, 0.644] | 0.488 [0.417, 0.574] | 0.612 [0.544, 0.676] | 0.497 · 0.696 | 0.542 · 0.523 | 0.734 · 0.685 | 0.551 · 0.537 | 0.562 · 0.291 |
| **CNN, mean pool** | 0.610 [0.551, 0.666] | 0.516 [0.440, 0.602] | 0.634 [0.568, 0.696] | 0.574 · 0.691 | 0.542 · 0.519 | 0.774 · 0.740 | 0.519 · 0.543 | 0.550 · 0.265 |
