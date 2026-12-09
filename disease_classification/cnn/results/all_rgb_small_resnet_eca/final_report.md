# Disease CNN: small ResNet + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_resnet_eca`.

**What finished.**

- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet + ECA, attention pool** | 0.676 [0.657, 0.694] | 0.837 [0.827, 0.848] | 0.668 · 0.882 | 0.667 · 0.852 | 0.723 · 0.901 | 0.633 · 0.752 | 0.703 · 0.852 |
| **small ResNet + ECA, mean pool** | 0.678 [0.660, 0.696] | 0.834 [0.824, 0.845] | 0.614 · 0.878 | 0.681 · 0.849 | 0.725 · 0.900 | 0.644 · 0.745 | 0.713 · 0.834 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet + ECA, attention pool** | 0.507 · 0.545 | 0.493 · 0.945 | 0.520 · 0.482 | 0.515 · 0.751 |
| **small ResNet + ECA, mean pool** | 0.489 · 0.537 | 0.553 · 0.944 | 0.531 · 0.499 | 0.527 · 0.755 |
