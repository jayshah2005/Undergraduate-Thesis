# Disease CNN: small ResNet, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_wd0.1_small_resnet`.

**What finished.**

- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet, attention pool** | 0.663 ± 0.017 | 0.827 ± 0.009 | 0.632 · 0.867 | 0.671 · 0.849 | 0.672 · 0.887 | 0.633 · 0.750 | 0.700 · 0.836 |
| **small ResNet, mean pool** | 0.652 ± 0.008 | 0.821 ± 0.011 | 0.629 · 0.866 | 0.651 · 0.836 | 0.658 · 0.853 | 0.621 · 0.752 | 0.681 · 0.820 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet, attention pool** | 0.507 · 0.556 | 0.568 · 0.950 | 0.522 · 0.463 | 0.506 · 0.731 |
| **small ResNet, mean pool** | 0.495 · 0.556 | 0.513 · 0.948 | 0.514 · 0.440 | 0.496 · 0.725 |
