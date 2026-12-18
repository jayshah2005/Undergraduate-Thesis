# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **CNN + CBAM, attention pool** | 0.685 ± 0.017 | 0.394 ± 0.011 | 0.718 · 0.488 | 0.740 · 0.582 | 0.607 · 0.442 | 0.607 · 0.193 | 0.731 · 0.413 |
| **CNN + CBAM, mean pool** | 0.690 ± 0.030 | 0.415 ± 0.022 | 0.702 · 0.519 | 0.721 · 0.564 | 0.674 · 0.496 | 0.609 · 0.185 | 0.729 · 0.412 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **CNN + CBAM, attention pool** | 0.509 · 0.424 | 0.484 · 0.006 | 0.451 · 0.440 | 0.509 · 0.116 |
| **CNN + CBAM, mean pool** | 0.490 · 0.408 | 0.471 · 0.008 | 0.471 · 0.477 | 0.484 · 0.133 |
