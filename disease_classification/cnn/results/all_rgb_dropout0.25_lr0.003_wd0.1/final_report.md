# Disease CNN: CNN, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_dropout0.25_lr0.003_wd0.1`.

**What finished.**

- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN, attention pool** | 0.654 ± 0.013 | 0.819 ± 0.007 | 0.613 · 0.864 | 0.637 · 0.823 | 0.690 · 0.880 | 0.632 · 0.760 | 0.694 · 0.827 |
| **CNN, mean pool** | 0.652 ± 0.010 | 0.817 ± 0.009 | 0.639 · 0.867 | 0.625 · 0.808 | 0.674 · 0.878 | 0.630 · 0.759 | 0.699 · 0.824 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN, attention pool** | 0.488 · 0.531 | 0.485 · 0.946 | 0.523 · 0.456 | 0.523 · 0.741 |
| **CNN, mean pool** | 0.484 · 0.530 | 0.507 · 0.943 | 0.528 · 0.452 | 0.488 · 0.716 |
