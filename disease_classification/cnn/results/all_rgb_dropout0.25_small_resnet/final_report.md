# Disease CNN: small ResNet, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_rgb_dropout0.25_small_resnet`.

**What finished.**

- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 | 0.792 | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet, attention pool** | 0.665 ± 0.010 | 0.824 ± 0.006 | 0.643 · 0.861 | 0.670 · 0.841 | 0.692 · 0.876 | 0.625 · 0.752 | 0.698 · 0.840 |
| **small ResNet, mean pool** | 0.653 ± 0.017 | 0.816 ± 0.012 | 0.635 · 0.865 | 0.642 · 0.829 | 0.654 · 0.852 | 0.630 · 0.752 | 0.695 · 0.822 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet, attention pool** | 0.492 · 0.541 | 0.562 · 0.950 | 0.525 · 0.438 | 0.524 · 0.742 |
| **small ResNet, mean pool** | 0.476 · 0.518 | 0.515 · 0.939 | 0.518 · 0.440 | 0.505 · 0.734 |
