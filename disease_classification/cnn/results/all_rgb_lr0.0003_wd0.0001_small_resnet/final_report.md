# Disease CNN: small ResNet, all 998 leaves, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_lr0.0003_wd0.0001_small_resnet`.

**What finished.**

- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet, attention pool** | 0.668 ± 0.006 | 0.828 ± 0.008 | 0.651 · 0.867 | 0.662 · 0.843 | 0.690 · 0.875 | 0.621 · 0.747 | 0.718 · 0.853 |
| **small ResNet, mean pool** | 0.666 ± 0.013 | 0.836 ± 0.007 | 0.645 · 0.874 | 0.665 · 0.846 | 0.686 · 0.890 | 0.633 · 0.759 | 0.698 · 0.835 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet, attention pool** | 0.496 · 0.535 | 0.541 · 0.945 | 0.527 · 0.468 | 0.507 · 0.745 |
| **small ResNet, mean pool** | 0.479 · 0.519 | 0.523 · 0.950 | 0.526 · 0.500 | 0.506 · 0.743 |
