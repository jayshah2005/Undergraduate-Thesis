# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_eca`.

**What finished.**

- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 |  |  |  |  |  |
| *variety-only rule* | 0.706 | 0.853 | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 | 0.808 | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **small ResNet + ECA, attention pool** | 0.673 ± 0.009 | 0.828 ± 0.003 | 0.612 · 0.830 | 0.683 · 0.846 | 0.696 · 0.880 | 0.659 · 0.770 | 0.682 · 0.856 |
| **small ResNet + ECA, mean pool** | 0.681 ± 0.011 | 0.834 ± 0.006 | 0.627 · 0.848 | 0.671 · 0.847 | 0.724 · 0.898 | 0.676 · 0.770 | 0.703 · 0.864 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **small ResNet + ECA, attention pool** | 0.506 · 0.556 | 0.531 · 0.950 | 0.552 · 0.443 | 0.518 · 0.711 |
| **small ResNet + ECA, mean pool** | 0.492 · 0.554 | 0.534 · 0.953 | 0.551 · 0.457 | 0.558 · 0.730 |
