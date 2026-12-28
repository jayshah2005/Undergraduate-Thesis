# Disease CNN: small ResNet + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_lr0.003_wd0.0001_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **small ResNet + ECA, attention pool** | 0.689 ± 0.013 | 0.404 ± 0.022 | 0.682 · 0.461 | 0.646 · 0.532 | 0.741 · 0.526 | 0.629 · 0.290 | 0.699 · 0.403 |
| **small ResNet + ECA, mean pool** | 0.692 ± 0.013 | 0.408 ± 0.020 | 0.709 · 0.461 | 0.665 · 0.552 | 0.723 · 0.526 | 0.632 · 0.313 | 0.694 · 0.394 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **small ResNet + ECA, attention pool** | 0.481 · 0.418 | 0.426 · 0.005 | 0.490 · 0.452 | 0.511 · 0.132 |
| **small ResNet + ECA, mean pool** | 0.471 · 0.421 | 0.425 · 0.005 | 0.489 · 0.456 | 0.525 · 0.129 |
