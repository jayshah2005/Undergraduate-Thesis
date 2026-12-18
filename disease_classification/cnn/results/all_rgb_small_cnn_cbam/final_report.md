# Disease CNN: CNN + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_cnn_cbam`.

**What finished.**

- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN + CBAM, attention pool** | 0.668 ± 0.020 | 0.834 ± 0.011 | 0.653 · 0.866 | 0.647 · 0.835 | 0.669 · 0.867 | 0.656 · 0.788 | 0.704 · 0.847 |
| **CNN + CBAM, mean pool** | 0.666 ± 0.007 | 0.829 ± 0.009 | 0.636 · 0.870 | 0.663 · 0.841 | 0.687 · 0.870 | 0.638 · 0.779 | 0.682 · 0.828 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + CBAM, attention pool** | 0.492 · 0.536 | 0.455 · 0.963 | 0.531 · 0.500 | 0.537 · 0.711 |
| **CNN + CBAM, mean pool** | 0.497 · 0.546 | 0.502 · 0.952 | 0.542 · 0.504 | 0.510 · 0.724 |
