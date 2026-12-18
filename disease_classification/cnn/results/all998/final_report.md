# Disease CNN: CNN, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **CNN, attention pool** | 0.701 ± 0.029 | 0.428 ± 0.040 | 0.732 · 0.514 | 0.720 · 0.613 | 0.658 · 0.468 | 0.621 · 0.236 | 0.746 · 0.437 |
| **CNN, mean pool** | 0.707 ± 0.023 | 0.438 ± 0.051 | 0.736 · 0.500 | 0.693 · 0.577 | 0.705 · 0.500 | 0.612 · 0.214 | 0.730 · 0.455 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **CNN, attention pool** | 0.501 · 0.446 | 0.467 · 0.005 | 0.474 · 0.474 | 0.507 · 0.112 |
| **CNN, mean pool** | 0.505 · 0.430 | 0.453 · 0.004 | 0.501 · 0.510 | 0.524 · 0.140 |
