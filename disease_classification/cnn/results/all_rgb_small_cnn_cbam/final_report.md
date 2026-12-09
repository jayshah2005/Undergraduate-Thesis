# Disease CNN: CNN + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_cnn_cbam`.

**What finished.**

- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN + CBAM, attention pool** | 0.676 [0.657, 0.695] | 0.844 [0.833, 0.856] | 0.647 · 0.885 | 0.674 · 0.865 | 0.682 · 0.879 | 0.652 · 0.793 | 0.709 · 0.858 |
| **CNN + CBAM, mean pool** | 0.676 [0.655, 0.696] | 0.838 [0.826, 0.853] | 0.635 · 0.883 | 0.691 · 0.862 | 0.703 · 0.879 | 0.646 · 0.773 | 0.678 · 0.842 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN + CBAM, attention pool** | 0.476 · 0.526 | 0.473 · 0.962 | 0.528 · 0.519 | 0.537 · 0.715 |
| **CNN + CBAM, mean pool** | 0.487 · 0.535 | 0.475 · 0.947 | 0.537 · 0.529 | 0.521 · 0.728 |
