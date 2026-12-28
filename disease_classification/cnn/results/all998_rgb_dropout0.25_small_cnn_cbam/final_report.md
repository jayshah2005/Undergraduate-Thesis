# Disease CNN: CNN + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_dropout0.25_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **CNN + CBAM, attention pool** | 0.693 ± 0.018 | 0.391 ± 0.032 | 0.698 · 0.489 | 0.673 · 0.533 | 0.723 · 0.529 | 0.614 · 0.217 | 0.717 · 0.423 |
| **CNN + CBAM, mean pool** | 0.677 ± 0.029 | 0.383 ± 0.033 | 0.694 · 0.471 | 0.660 · 0.574 | 0.706 · 0.523 | 0.615 · 0.229 | 0.677 · 0.398 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **CNN + CBAM, attention pool** | 0.498 · 0.383 | 0.451 · 0.004 | 0.477 · 0.447 | 0.516 · 0.121 |
| **CNN + CBAM, mean pool** | 0.460 · 0.381 | 0.440 · 0.006 | 0.482 · 0.441 | 0.498 · 0.133 |
