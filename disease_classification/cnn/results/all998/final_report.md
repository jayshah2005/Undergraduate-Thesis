# Disease CNN: CNN, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **CNN, attention pool** | 0.721 [0.704, 0.737] | 0.436 [0.411, 0.468] | 0.750 · 0.519 | 0.759 · 0.647 | 0.688 · 0.485 | 0.627 · 0.230 | 0.761 · 0.432 |
| **CNN, mean pool** | 0.725 [0.708, 0.742] | 0.470 [0.439, 0.510] | 0.745 · 0.502 | 0.756 · 0.604 | 0.725 · 0.503 | 0.627 · 0.225 | 0.747 · 0.454 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **CNN, attention pool** | 0.498 · 0.472 | 0.484 · 0.004 | 0.458 · 0.456 | 0.509 · 0.110 |
| **CNN, mean pool** | 0.498 · 0.444 | 0.478 · 0.004 | 0.482 · 0.523 | 0.504 · 0.162 |
