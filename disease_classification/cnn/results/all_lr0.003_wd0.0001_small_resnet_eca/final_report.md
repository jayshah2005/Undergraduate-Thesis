# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_lr0.003_wd0.0001_small_resnet_eca`.

**What finished.**

- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **small ResNet + ECA, attention pool** | 0.673 ± 0.018 | 0.822 ± 0.014 | 0.644 · 0.828 | 0.687 · 0.847 | 0.689 · 0.868 | 0.654 · 0.767 | 0.702 · 0.867 |
| **small ResNet + ECA, mean pool** | 0.675 ± 0.016 | 0.823 ± 0.006 | 0.651 · 0.831 | 0.674 · 0.845 | 0.705 · 0.885 | 0.660 · 0.766 | 0.684 · 0.845 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **small ResNet + ECA, attention pool** | 0.495 · 0.535 | 0.558 · 0.946 | 0.538 · 0.431 | 0.504 · 0.703 |
| **small ResNet + ECA, mean pool** | 0.488 · 0.525 | 0.534 · 0.945 | 0.535 · 0.437 | 0.540 · 0.709 |
