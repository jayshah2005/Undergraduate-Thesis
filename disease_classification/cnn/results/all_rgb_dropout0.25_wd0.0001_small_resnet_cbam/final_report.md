# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_dropout0.25_wd0.0001_small_resnet_cbam`.

**What finished.**

- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet + CBAM, attention pool** | 0.677 ± 0.007 | 0.833 ± 0.004 | 0.651 · 0.861 | 0.667 · 0.837 | 0.713 · 0.903 | 0.635 · 0.760 | 0.707 · 0.846 |
| **small ResNet + CBAM, mean pool** | 0.671 ± 0.006 | 0.831 ± 0.003 | 0.652 · 0.872 | 0.646 · 0.825 | 0.711 · 0.888 | 0.627 · 0.754 | 0.706 · 0.849 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet + CBAM, attention pool** | 0.515 · 0.556 | 0.534 · 0.946 | 0.536 · 0.479 | 0.525 · 0.737 |
| **small ResNet + CBAM, mean pool** | 0.511 · 0.565 | 0.528 · 0.946 | 0.525 · 0.451 | 0.511 · 0.734 |
