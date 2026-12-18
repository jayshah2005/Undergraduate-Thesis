# Disease CNN: small ResNet, all 998 leaves, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet`.

**What finished.**

- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **small ResNet, attention pool** | 0.678 ± 0.013 | 0.822 ± 0.010 | 0.654 · 0.837 | 0.671 · 0.841 | 0.730 · 0.888 | 0.666 · 0.772 | 0.685 · 0.824 |
| **small ResNet, mean pool** | 0.658 ± 0.014 | 0.816 ± 0.013 | 0.631 · 0.836 | 0.638 · 0.838 | 0.693 · 0.876 | 0.656 · 0.771 | 0.667 · 0.826 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **small ResNet, attention pool** | 0.485 · 0.525 | 0.541 · 0.952 | 0.539 · 0.436 | 0.527 · 0.688 |
| **small ResNet, mean pool** | 0.475 · 0.506 | 0.561 · 0.951 | 0.537 · 0.445 | 0.522 · 0.705 |
