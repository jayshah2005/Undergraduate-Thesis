# Disease CNN: CNN + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_dropout0.25_lr0.0003_wd0.1_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **CNN + CBAM, attention pool** | 0.684 ± 0.016 | 0.389 ± 0.036 | 0.712 · 0.478 | 0.667 · 0.530 | 0.691 · 0.499 | 0.603 · 0.198 | 0.705 · 0.415 |
| **CNN + CBAM, mean pool** | 0.689 ± 0.010 | 0.389 ± 0.014 | 0.726 · 0.494 | 0.642 · 0.515 | 0.721 · 0.529 | 0.605 · 0.215 | 0.709 · 0.420 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **CNN + CBAM, attention pool** | 0.485 · 0.383 | 0.456 · 0.005 | 0.472 · 0.454 | 0.468 · 0.110 |
| **CNN + CBAM, mean pool** | 0.474 · 0.371 | 0.449 · 0.004 | 0.479 · 0.469 | 0.471 · 0.137 |
