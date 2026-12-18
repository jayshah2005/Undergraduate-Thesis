# Disease CNN: small ResNet + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_resnet_eca`.

**What finished.**

- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet + ECA, attention pool** | 0.671 ± 0.007 | 0.830 ± 0.004 | 0.659 · 0.869 | 0.666 · 0.849 | 0.709 · 0.895 | 0.633 · 0.751 | 0.695 · 0.839 |
| **small ResNet + ECA, mean pool** | 0.670 ± 0.008 | 0.829 ± 0.006 | 0.642 · 0.874 | 0.670 · 0.843 | 0.704 · 0.889 | 0.633 · 0.746 | 0.691 · 0.824 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet + ECA, attention pool** | 0.498 · 0.552 | 0.528 · 0.945 | 0.523 · 0.462 | 0.532 · 0.745 |
| **small ResNet + ECA, mean pool** | 0.498 · 0.542 | 0.532 · 0.946 | 0.531 · 0.473 | 0.515 · 0.735 |
