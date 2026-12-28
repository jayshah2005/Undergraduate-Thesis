# Disease CNN: CNN + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_wd0.0001_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **CNN + ECA, attention pool** | 0.673 ± 0.009 | 0.392 ± 0.022 | 0.729 · 0.500 | 0.668 · 0.529 | 0.610 · 0.497 | 0.625 · 0.210 | 0.740 · 0.450 |
| **CNN + ECA, mean pool** | 0.704 ± 0.022 | 0.414 ± 0.016 | 0.722 · 0.495 | 0.734 · 0.567 | 0.678 · 0.504 | 0.624 · 0.202 | 0.745 · 0.455 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **CNN + ECA, attention pool** | 0.498 · 0.410 | 0.455 · 0.005 | 0.464 · 0.451 | 0.503 · 0.125 |
| **CNN + ECA, mean pool** | 0.500 · 0.408 | 0.475 · 0.008 | 0.475 · 0.462 | 0.502 · 0.131 |
