# Disease CNN: CNN + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **CNN + ECA, attention pool** | 0.725 [0.708, 0.742] | 0.427 [0.403, 0.458] | 0.765 · 0.512 | 0.737 · 0.606 | 0.681 · 0.454 | 0.633 · 0.223 | 0.777 · 0.411 |
| **CNN + ECA, mean pool** | 0.725 [0.711, 0.740] | 0.418 [0.397, 0.448] | 0.757 · 0.506 | 0.756 · 0.586 | 0.700 · 0.531 | 0.630 · 0.202 | 0.767 · 0.485 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **CNN + ECA, attention pool** | 0.494 · 0.384 | 0.468 · 0.006 | 0.505 · 0.472 | 0.505 · 0.145 |
| **CNN + ECA, mean pool** | 0.499 · 0.425 | 0.470 · 0.006 | 0.470 · 0.447 | 0.520 · 0.107 |
