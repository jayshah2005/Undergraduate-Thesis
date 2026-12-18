# Disease CNN: CNN + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **CNN + ECA, attention pool** | 0.693 ± 0.024 | 0.421 ± 0.027 | 0.736 · 0.508 | 0.683 · 0.569 | 0.648 · 0.490 | 0.632 · 0.203 | 0.732 · 0.428 |
| **CNN + ECA, mean pool** | 0.702 ± 0.022 | 0.409 ± 0.009 | 0.739 · 0.503 | 0.703 · 0.555 | 0.675 · 0.536 | 0.612 · 0.206 | 0.755 · 0.466 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **CNN + ECA, attention pool** | 0.488 · 0.400 | 0.458 · 0.006 | 0.495 · 0.487 | 0.508 · 0.122 |
| **CNN + ECA, mean pool** | 0.509 · 0.424 | 0.462 · 0.008 | 0.466 · 0.458 | 0.505 · 0.122 |
