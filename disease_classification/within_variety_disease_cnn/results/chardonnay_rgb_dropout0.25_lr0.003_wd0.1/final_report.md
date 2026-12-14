# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.1`.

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
| **CNN, attention pool** | 0.548 [0.513, 0.584] | 0.584 [0.537, 0.641] | 0.535 · 0.586 | 0.500 · 0.712 | 0.500 · 0.682 | 0.475 · 0.267 | 0.495 · 0.564 |
| **CNN, mean pool** | 0.556 [0.519, 0.595] | 0.586 [0.537, 0.646] | 0.538 · 0.607 | 0.510 · 0.718 | 0.500 · 0.631 | 0.475 · 0.254 | 0.530 · 0.575 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.612 [0.562, 0.660] | 0.499 [0.431, 0.580] | 0.502 · 0.686 | 0.542 · 0.528 | 0.722 · 0.727 | 0.553 · 0.557 | 0.550 · 0.284 |
| **CNN, mean pool** | 0.634 [0.580, 0.683] | 0.514 [0.442, 0.595] | 0.588 · 0.686 | 0.542 · 0.517 | 0.777 · 0.758 | 0.547 · 0.543 | 0.562 · 0.267 |
