# Disease CNN: CNN + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_lr0.003_wd0.1_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **CNN + ECA, attention pool** | 0.670 ± 0.022 | 0.390 ± 0.028 | 0.666 · 0.467 | 0.636 · 0.531 | 0.668 · 0.489 | 0.626 · 0.315 | 0.703 · 0.382 |
| **CNN + ECA, mean pool** | 0.672 ± 0.015 | 0.406 ± 0.011 | 0.690 · 0.472 | 0.646 · 0.522 | 0.701 · 0.518 | 0.617 · 0.348 | 0.638 · 0.366 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **CNN + ECA, attention pool** | 0.498 · 0.413 | 0.408 · 0.005 | 0.469 · 0.447 | 0.517 · 0.140 |
| **CNN + ECA, mean pool** | 0.472 · 0.426 | 0.418 · 0.005 | 0.484 · 0.460 | 0.520 · 0.138 |
