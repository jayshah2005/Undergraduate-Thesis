# Disease CNN: CNN + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_lr0.0003_wd0.1_small_cnn_cbam`.

**What finished.**

- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN + CBAM, attention pool** | 0.677 ± 0.011 | 0.838 ± 0.007 | 0.672 · 0.876 | 0.665 · 0.853 | 0.697 · 0.876 | 0.642 · 0.773 | 0.709 · 0.852 |
| **CNN + CBAM, mean pool** | 0.679 ± 0.010 | 0.838 ± 0.003 | 0.663 · 0.867 | 0.681 · 0.861 | 0.691 · 0.877 | 0.647 · 0.772 | 0.711 · 0.841 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + CBAM, attention pool** | 0.494 · 0.533 | 0.500 · 0.953 | 0.527 · 0.517 | 0.527 · 0.727 |
| **CNN + CBAM, mean pool** | 0.508 · 0.552 | 0.490 · 0.952 | 0.529 · 0.514 | 0.522 · 0.726 |
