# Disease CNN: small ResNet, all 998 leaves, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_lr0.0003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **small ResNet, attention pool** | 0.683 ± 0.021 | 0.384 ± 0.023 | 0.699 · 0.487 | 0.663 · 0.510 | 0.722 · 0.522 | 0.605 · 0.250 | 0.677 · 0.396 |
| **small ResNet, mean pool** | 0.684 ± 0.008 | 0.401 ± 0.018 | 0.716 · 0.471 | 0.647 · 0.527 | 0.718 · 0.526 | 0.616 · 0.283 | 0.692 · 0.400 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **small ResNet, attention pool** | 0.487 · 0.394 | 0.424 · 0.005 | 0.483 · 0.434 | 0.500 · 0.116 |
| **small ResNet, mean pool** | 0.470 · 0.392 | 0.429 · 0.005 | 0.488 · 0.459 | 0.477 · 0.118 |
