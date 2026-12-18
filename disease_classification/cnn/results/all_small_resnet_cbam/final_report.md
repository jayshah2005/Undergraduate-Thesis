# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_small_resnet_cbam`.

**What finished.**

- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **small ResNet + CBAM, attention pool** | 0.672 ± 0.009 | 0.830 ± 0.005 | 0.626 · 0.851 | 0.659 · 0.841 | 0.728 · 0.894 | 0.660 · 0.767 | 0.673 · 0.867 |
| **small ResNet + CBAM, mean pool** | 0.673 ± 0.013 | 0.831 ± 0.006 | 0.625 · 0.846 | 0.675 · 0.846 | 0.693 · 0.879 | 0.657 · 0.771 | 0.700 · 0.863 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **small ResNet + CBAM, attention pool** | 0.506 · 0.553 | 0.541 · 0.948 | 0.546 · 0.469 | 0.525 · 0.705 |
| **small ResNet + CBAM, mean pool** | 0.500 · 0.554 | 0.549 · 0.948 | 0.545 · 0.456 | 0.505 · 0.717 |
