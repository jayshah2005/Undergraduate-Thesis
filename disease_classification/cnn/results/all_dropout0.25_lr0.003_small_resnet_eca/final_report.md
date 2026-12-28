# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet_eca`.

**What finished.**

- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **small ResNet + ECA, attention pool** | 0.666 ± 0.012 | 0.824 ± 0.007 | 0.622 · 0.825 | 0.676 · 0.833 | 0.697 · 0.886 | 0.658 · 0.772 | 0.677 · 0.854 |
| **small ResNet + ECA, mean pool** | 0.666 ± 0.018 | 0.827 ± 0.010 | 0.650 · 0.837 | 0.683 · 0.844 | 0.699 · 0.887 | 0.659 · 0.762 | 0.649 · 0.860 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **small ResNet + ECA, attention pool** | 0.495 · 0.551 | 0.549 · 0.948 | 0.539 · 0.435 | 0.501 · 0.706 |
| **small ResNet + ECA, mean pool** | 0.493 · 0.543 | 0.529 · 0.950 | 0.532 · 0.450 | 0.510 · 0.694 |
