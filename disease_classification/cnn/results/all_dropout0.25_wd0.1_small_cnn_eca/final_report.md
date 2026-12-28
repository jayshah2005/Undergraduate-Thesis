# Disease CNN: CNN + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_dropout0.25_wd0.1_small_cnn_eca`.

**What finished.**

- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **CNN + ECA, attention pool** | 0.666 ± 0.010 | 0.820 ± 0.010 | 0.652 · 0.821 | 0.669 · 0.839 | 0.709 · 0.896 | 0.664 · 0.764 | 0.668 · 0.831 |
| **CNN + ECA, mean pool** | 0.673 ± 0.015 | 0.821 ± 0.007 | 0.641 · 0.827 | 0.675 · 0.839 | 0.721 · 0.894 | 0.667 · 0.759 | 0.667 · 0.811 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **CNN + ECA, attention pool** | 0.474 · 0.530 | 0.592 · 0.950 | 0.534 · 0.456 | 0.498 · 0.688 |
| **CNN + ECA, mean pool** | 0.480 · 0.524 | 0.574 · 0.960 | 0.541 · 0.466 | 0.514 · 0.695 |
