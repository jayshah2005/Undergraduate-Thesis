# Disease CNN: CNN, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_lr0.003_wd0.1`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **CNN, attention pool** | 0.669 ± 0.010 | 0.410 ± 0.031 | 0.663 · 0.461 | 0.636 · 0.542 | 0.712 · 0.515 | 0.629 · 0.338 | 0.638 · 0.366 |
| **CNN, mean pool** | 0.671 ± 0.006 | 0.408 ± 0.024 | 0.677 · 0.475 | 0.652 · 0.550 | 0.694 · 0.513 | 0.611 · 0.343 | 0.652 · 0.374 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **CNN, attention pool** | 0.482 · 0.439 | 0.399 · 0.005 | 0.491 · 0.471 | 0.535 · 0.147 |
| **CNN, mean pool** | 0.463 · 0.412 | 0.411 · 0.005 | 0.499 · 0.481 | 0.505 · 0.137 |
