# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_lr0.0003_wd0.1_small_resnet_cbam`.

**What finished.**

- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet + CBAM, attention pool** | 0.672 ± 0.019 | 0.838 ± 0.006 | 0.657 · 0.877 | 0.653 · 0.845 | 0.699 · 0.897 | 0.631 · 0.761 | 0.712 · 0.858 |
| **small ResNet + CBAM, mean pool** | 0.678 ± 0.010 | 0.841 ± 0.004 | 0.647 · 0.881 | 0.660 · 0.846 | 0.716 · 0.897 | 0.633 · 0.754 | 0.716 · 0.851 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet + CBAM, attention pool** | 0.501 · 0.560 | 0.545 · 0.947 | 0.530 · 0.481 | 0.508 · 0.735 |
| **small ResNet + CBAM, mean pool** | 0.521 · 0.594 | 0.516 · 0.947 | 0.521 · 0.485 | 0.516 · 0.747 |
