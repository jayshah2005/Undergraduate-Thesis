# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_small_resnet_cbam`.

**What finished.**

- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **small ResNet + CBAM, attention pool** | 0.689 [0.670, 0.708] | 0.842 [0.833, 0.853] | 0.643 · 0.856 | 0.686 · 0.850 | 0.757 · 0.899 | 0.667 · 0.771 | 0.685 · 0.879 |
| **small ResNet + CBAM, mean pool** | 0.690 [0.671, 0.708] | 0.844 [0.834, 0.854] | 0.662 · 0.855 | 0.683 · 0.856 | 0.698 · 0.886 | 0.681 · 0.782 | 0.719 · 0.878 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **small ResNet + CBAM, attention pool** | 0.495 · 0.540 | 0.533 · 0.944 | 0.558 · 0.494 | 0.535 · 0.718 |
| **small ResNet + CBAM, mean pool** | 0.492 · 0.542 | 0.529 · 0.950 | 0.547 · 0.482 | 0.521 · 0.724 |
