# Disease CNN: CNN, all 998 leaves, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_lr0.0003_wd0.1`.

**What finished.**

- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **CNN, attention pool** | 0.688 [0.670, 0.707] | 0.835 [0.823, 0.847] | 0.670 · 0.852 | 0.688 · 0.854 | 0.714 · 0.895 | 0.696 · 0.779 | 0.690 · 0.868 |
| **CNN, mean pool** | 0.693 [0.676, 0.709] | 0.840 [0.830, 0.851] | 0.675 · 0.855 | 0.679 · 0.837 | 0.725 · 0.906 | 0.673 · 0.783 | 0.714 · 0.869 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **CNN, attention pool** | 0.461 · 0.510 | 0.524 · 0.948 | 0.553 · 0.456 | 0.558 · 0.724 |
| **CNN, mean pool** | 0.496 · 0.544 | 0.537 · 0.949 | 0.555 · 0.501 | 0.507 · 0.723 |
