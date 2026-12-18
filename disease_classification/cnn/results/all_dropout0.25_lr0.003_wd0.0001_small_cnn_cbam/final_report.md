# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam`.

**What finished.**

- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **CNN + CBAM, attention pool** | 0.664 ± 0.010 | 0.813 ± 0.015 | 0.637 · 0.839 | 0.649 · 0.825 | 0.702 · 0.878 | 0.662 · 0.776 | 0.674 · 0.800 |
| **CNN + CBAM, mean pool** | 0.662 ± 0.013 | 0.818 ± 0.007 | 0.628 · 0.839 | 0.660 · 0.834 | 0.687 · 0.879 | 0.651 · 0.777 | 0.684 · 0.827 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **CNN + CBAM, attention pool** | 0.474 · 0.529 | 0.517 · 0.951 | 0.547 · 0.475 | 0.534 · 0.687 |
| **CNN + CBAM, mean pool** | 0.488 · 0.540 | 0.563 · 0.952 | 0.542 · 0.451 | 0.506 · 0.696 |
