# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_dropout0.25_wd0.1_small_resnet_cbam`.

**What finished.**

- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet + CBAM, attention pool** | 0.674 ± 0.009 | 0.836 ± 0.004 | 0.656 · 0.872 | 0.655 · 0.842 | 0.724 · 0.906 | 0.627 · 0.758 | 0.713 · 0.845 |
| **small ResNet + CBAM, mean pool** | 0.667 ± 0.007 | 0.830 ± 0.006 | 0.635 · 0.870 | 0.651 · 0.834 | 0.717 · 0.897 | 0.631 · 0.755 | 0.696 · 0.840 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet + CBAM, attention pool** | 0.499 · 0.543 | 0.531 · 0.948 | 0.532 · 0.493 | 0.524 · 0.731 |
| **small ResNet + CBAM, mean pool** | 0.482 · 0.537 | 0.514 · 0.944 | 0.525 · 0.480 | 0.520 · 0.748 |
