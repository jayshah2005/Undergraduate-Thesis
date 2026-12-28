# Disease CNN: CNN + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_dropout0.25_lr0.003_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **CNN + ECA, attention pool** | 0.672 ± 0.033 | 0.384 ± 0.018 | 0.678 · 0.488 | 0.616 · 0.486 | 0.703 · 0.497 | 0.615 · 0.329 | 0.700 · 0.394 |
| **CNN + ECA, mean pool** | 0.669 ± 0.020 | 0.399 ± 0.017 | 0.693 · 0.466 | 0.627 · 0.504 | 0.694 · 0.502 | 0.613 · 0.315 | 0.671 · 0.398 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **CNN + ECA, attention pool** | 0.490 · 0.404 | 0.398 · 0.005 | 0.477 · 0.445 | 0.512 · 0.131 |
| **CNN + ECA, mean pool** | 0.477 · 0.413 | 0.409 · 0.005 | 0.479 · 0.467 | 0.513 · 0.148 |
