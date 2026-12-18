# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_cbam`.

**What finished.**

- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **CNN + CBAM, attention pool** | 0.673 ± 0.008 | 0.835 ± 0.006 | 0.642 · 0.861 | 0.661 · 0.853 | 0.715 · 0.880 | 0.658 · 0.775 | 0.680 · 0.849 |
| **CNN + CBAM, mean pool** | 0.678 ± 0.007 | 0.834 ± 0.002 | 0.640 · 0.840 | 0.677 · 0.855 | 0.713 · 0.872 | 0.659 · 0.776 | 0.684 · 0.853 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **CNN + CBAM, attention pool** | 0.479 · 0.528 | 0.561 · 0.951 | 0.543 · 0.474 | 0.542 · 0.730 |
| **CNN + CBAM, mean pool** | 0.492 · 0.543 | 0.559 · 0.952 | 0.554 · 0.492 | 0.534 · 0.709 |
