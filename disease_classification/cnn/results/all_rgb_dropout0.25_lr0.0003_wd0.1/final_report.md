# Disease CNN: CNN, all 998 leaves, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_dropout0.25_lr0.0003_wd0.1`.

**What finished.**

- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN, attention pool** | 0.668 ± 0.009 | 0.832 ± 0.008 | 0.649 · 0.872 | 0.660 · 0.845 | 0.694 · 0.885 | 0.638 · 0.755 | 0.706 · 0.857 |
| **CNN, mean pool** | 0.667 ± 0.011 | 0.832 ± 0.012 | 0.635 · 0.871 | 0.647 · 0.836 | 0.699 · 0.893 | 0.644 · 0.758 | 0.712 · 0.845 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN, attention pool** | 0.481 · 0.519 | 0.490 · 0.947 | 0.528 · 0.487 | 0.515 · 0.722 |
| **CNN, mean pool** | 0.470 · 0.513 | 0.539 · 0.950 | 0.523 · 0.503 | 0.522 · 0.750 |
