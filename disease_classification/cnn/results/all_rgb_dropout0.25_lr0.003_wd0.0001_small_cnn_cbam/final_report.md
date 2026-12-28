# Disease CNN: CNN + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam`.

**What finished.**

- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN + CBAM, attention pool** | 0.661 ± 0.010 | 0.825 ± 0.006 | 0.648 · 0.872 | 0.650 · 0.840 | 0.668 · 0.876 | 0.650 · 0.769 | 0.669 · 0.819 |
| **CNN + CBAM, mean pool** | 0.650 ± 0.009 | 0.815 ± 0.014 | 0.632 · 0.874 | 0.662 · 0.839 | 0.622 · 0.835 | 0.644 · 0.771 | 0.675 · 0.812 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + CBAM, attention pool** | 0.498 · 0.555 | 0.513 · 0.946 | 0.525 · 0.470 | 0.516 · 0.716 |
| **CNN + CBAM, mean pool** | 0.490 · 0.542 | 0.464 · 0.945 | 0.535 · 0.454 | 0.496 · 0.712 |
