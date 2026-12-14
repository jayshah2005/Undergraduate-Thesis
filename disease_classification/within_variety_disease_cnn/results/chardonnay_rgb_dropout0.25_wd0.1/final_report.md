# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_wd0.1`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN, attention pool** | 0.562 [0.522, 0.598] | 0.551 [0.509, 0.611] | 0.482 · 0.564 | 0.494 · 0.664 | 0.500 · 0.674 | 0.475 · 0.277 | 0.600 · 0.525 |
| **CNN, mean pool** | 0.563 [0.523, 0.603] | 0.547 [0.499, 0.609] | 0.613 · 0.581 | 0.500 · 0.658 | 0.486 · 0.645 | 0.450 · 0.251 | 0.547 · 0.541 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.599 [0.546, 0.651] | 0.489 [0.420, 0.571] | 0.535 · 0.682 | 0.558 · 0.525 | 0.752 · 0.721 | 0.500 · 0.526 | 0.562 · 0.270 |
| **CNN, mean pool** | 0.602 [0.541, 0.658] | 0.491 [0.418, 0.578] | 0.580 · 0.684 | 0.542 · 0.522 | 0.774 · 0.734 | 0.535 · 0.540 | 0.550 · 0.259 |
