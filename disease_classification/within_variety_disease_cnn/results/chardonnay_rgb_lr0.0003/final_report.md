# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003`.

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
| **CNN, attention pool** | 0.584 [0.545, 0.621] | 0.555 [0.517, 0.614] | 0.473 · 0.539 | 0.547 · 0.694 | 0.500 · 0.674 | 0.500 · 0.338 | 0.645 · 0.550 |
| **CNN, mean pool** | 0.556 [0.508, 0.604] | 0.562 [0.519, 0.626] | 0.489 · 0.533 | 0.576 · 0.732 | 0.471 · 0.661 | 0.500 · 0.367 | 0.572 · 0.567 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.609 [0.548, 0.665] | 0.487 [0.413, 0.573] | 0.559 · 0.684 | 0.542 · 0.522 | 0.815 · 0.714 | 0.535 · 0.543 | 0.550 · 0.258 |
| **CNN, mean pool** | 0.596 [0.537, 0.652] | 0.493 [0.418, 0.577] | 0.538 · 0.676 | 0.542 · 0.516 | 0.747 · 0.736 | 0.535 · 0.557 | 0.600 · 0.268 |
