# Disease CNN: CNN + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_small_cnn_eca`.

**What finished.**

- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **CNN + ECA, attention pool** | 0.664 ± 0.013 | 0.815 ± 0.009 | 0.649 · 0.813 | 0.653 · 0.833 | 0.716 · 0.880 | 0.658 · 0.761 | 0.666 · 0.834 |
| **CNN + ECA, mean pool** | 0.663 ± 0.018 | 0.825 ± 0.009 | 0.610 · 0.825 | 0.644 · 0.843 | 0.711 · 0.894 | 0.658 · 0.764 | 0.688 · 0.837 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **CNN + ECA, attention pool** | 0.479 · 0.518 | 0.563 · 0.952 | 0.525 · 0.437 | 0.513 · 0.702 |
| **CNN + ECA, mean pool** | 0.483 · 0.527 | 0.524 · 0.956 | 0.545 · 0.459 | 0.503 · 0.691 |
