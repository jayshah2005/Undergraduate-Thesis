# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_lr0.003_wd0.1_small_cnn_cbam`.

**What finished.**

- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **CNN + CBAM, attention pool** | 0.660 ± 0.005 | 0.824 ± 0.007 | 0.635 · 0.848 | 0.646 · 0.842 | 0.687 · 0.881 | 0.658 · 0.774 | 0.667 · 0.823 |
| **CNN + CBAM, mean pool** | 0.660 ± 0.010 | 0.825 ± 0.013 | 0.598 · 0.831 | 0.650 · 0.844 | 0.684 · 0.879 | 0.677 · 0.780 | 0.689 · 0.851 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **CNN + CBAM, attention pool** | 0.488 · 0.538 | 0.556 · 0.954 | 0.535 · 0.447 | 0.510 · 0.685 |
| **CNN + CBAM, mean pool** | 0.482 · 0.534 | 0.578 · 0.958 | 0.539 · 0.458 | 0.496 · 0.687 |
