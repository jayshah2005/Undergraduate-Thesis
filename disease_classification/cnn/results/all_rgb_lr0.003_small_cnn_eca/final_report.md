# Disease CNN: CNN + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_lr0.003_small_cnn_eca`.

**What finished.**

- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN + ECA, attention pool** | 0.657 ± 0.008 | 0.818 ± 0.014 | 0.650 · 0.874 | 0.630 · 0.829 | 0.706 · 0.886 | 0.632 · 0.753 | 0.680 · 0.796 |
| **CNN + ECA, mean pool** | 0.666 ± 0.010 | 0.831 ± 0.006 | 0.623 · 0.864 | 0.648 · 0.833 | 0.689 · 0.882 | 0.640 · 0.763 | 0.715 · 0.852 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + ECA, attention pool** | 0.486 · 0.524 | 0.521 · 0.945 | 0.521 · 0.446 | 0.521 · 0.737 |
| **CNN + ECA, mean pool** | 0.487 · 0.538 | 0.544 · 0.945 | 0.527 · 0.461 | 0.504 · 0.724 |
