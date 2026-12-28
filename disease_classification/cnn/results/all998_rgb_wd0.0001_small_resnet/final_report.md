# Disease CNN: small ResNet, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_wd0.0001_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **small ResNet, attention pool** | 0.675 ± 0.021 | 0.409 ± 0.021 | 0.667 · 0.462 | 0.652 · 0.534 | 0.712 · 0.529 | 0.613 · 0.281 | 0.692 · 0.405 |
| **small ResNet, mean pool** | 0.677 ± 0.011 | 0.409 ± 0.013 | 0.689 · 0.477 | 0.649 · 0.505 | 0.708 · 0.519 | 0.621 · 0.296 | 0.658 · 0.381 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **small ResNet, attention pool** | 0.480 · 0.449 | 0.418 · 0.005 | 0.482 · 0.461 | 0.488 · 0.121 |
| **small ResNet, mean pool** | 0.476 · 0.428 | 0.423 · 0.005 | 0.495 · 0.471 | 0.503 · 0.137 |
