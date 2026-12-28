# Disease CNN: small ResNet, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_dropout0.25_lr0.003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **small ResNet, attention pool** | 0.683 ± 0.004 | 0.411 ± 0.030 | 0.706 · 0.468 | 0.643 · 0.550 | 0.721 · 0.524 | 0.619 · 0.359 | 0.666 · 0.381 |
| **small ResNet, mean pool** | 0.674 ± 0.014 | 0.412 ± 0.020 | 0.679 · 0.469 | 0.640 · 0.542 | 0.742 · 0.530 | 0.625 · 0.389 | 0.619 · 0.368 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **small ResNet, attention pool** | 0.479 · 0.434 | 0.417 · 0.005 | 0.485 · 0.466 | 0.529 · 0.136 |
| **small ResNet, mean pool** | 0.474 · 0.449 | 0.405 · 0.005 | 0.494 · 0.463 | 0.524 · 0.147 |
