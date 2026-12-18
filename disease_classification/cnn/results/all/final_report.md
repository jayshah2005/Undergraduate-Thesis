# Disease CNN: CNN, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all`.

**What finished.**

- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **CNN, attention pool** | 0.669 ± 0.012 | 0.823 ± 0.003 | 0.616 · 0.853 | 0.657 · 0.827 | 0.705 · 0.891 | 0.674 · 0.773 | 0.689 · 0.838 |
| **CNN, mean pool** | 0.677 ± 0.010 | 0.826 ± 0.004 | 0.651 · 0.838 | 0.669 · 0.841 | 0.718 · 0.891 | 0.670 · 0.766 | 0.682 · 0.838 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **CNN, attention pool** | 0.498 · 0.543 | 0.518 · 0.948 | 0.538 · 0.453 | 0.508 · 0.715 |
| **CNN, mean pool** | 0.503 · 0.541 | 0.529 · 0.952 | 0.551 · 0.473 | 0.521 · 0.706 |
