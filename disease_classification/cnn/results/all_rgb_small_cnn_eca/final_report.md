# Disease CNN: CNN + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_cnn_eca`.

**What finished.**

- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN + ECA, attention pool** | 0.666 ± 0.010 | 0.828 ± 0.008 | 0.638 · 0.866 | 0.665 · 0.845 | 0.702 · 0.894 | 0.630 · 0.758 | 0.681 · 0.815 |
| **CNN + ECA, mean pool** | 0.661 ± 0.015 | 0.830 ± 0.011 | 0.639 · 0.869 | 0.636 · 0.828 | 0.705 · 0.902 | 0.626 · 0.747 | 0.690 · 0.840 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + ECA, attention pool** | 0.495 · 0.539 | 0.512 · 0.945 | 0.529 · 0.502 | 0.516 · 0.738 |
| **CNN + ECA, mean pool** | 0.475 · 0.526 | 0.552 · 0.948 | 0.529 · 0.509 | 0.517 · 0.746 |
