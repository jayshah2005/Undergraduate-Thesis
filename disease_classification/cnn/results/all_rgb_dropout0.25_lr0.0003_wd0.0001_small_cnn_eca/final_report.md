# Disease CNN: CNN + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_dropout0.25_lr0.0003_wd0.0001_small_cnn_eca`.

**What finished.**

- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN + ECA, attention pool** | 0.673 ± 0.010 | 0.832 ± 0.004 | 0.642 · 0.857 | 0.670 · 0.838 | 0.714 · 0.899 | 0.630 · 0.747 | 0.702 · 0.838 |
| **CNN + ECA, mean pool** | 0.670 ± 0.012 | 0.830 ± 0.009 | 0.636 · 0.863 | 0.671 · 0.844 | 0.716 · 0.903 | 0.635 · 0.749 | 0.683 · 0.827 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + ECA, attention pool** | 0.484 · 0.530 | 0.497 · 0.948 | 0.543 · 0.514 | 0.518 · 0.739 |
| **CNN + ECA, mean pool** | 0.494 · 0.544 | 0.552 · 0.947 | 0.526 · 0.501 | 0.526 · 0.747 |
