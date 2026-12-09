# Disease CNN: CNN, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb`.

**What finished.**

- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **CNN, attention pool** | 0.669 [0.650, 0.688] | 0.838 [0.827, 0.849] | 0.632 · 0.873 | 0.672 · 0.852 | 0.709 · 0.906 | 0.635 · 0.759 | 0.700 · 0.850 |
| **CNN, mean pool** | 0.671 [0.652, 0.689] | 0.832 [0.823, 0.842] | 0.642 · 0.874 | 0.657 · 0.848 | 0.711 · 0.885 | 0.640 · 0.760 | 0.706 · 0.842 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **CNN, attention pool** | 0.492 · 0.533 | 0.502 · 0.949 | 0.528 · 0.503 | 0.498 · 0.755 |
| **CNN, mean pool** | 0.492 · 0.521 | 0.563 · 0.943 | 0.525 · 0.486 | 0.498 · 0.722 |
