# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **CNN + CBAM, attention pool** | 0.697 ± 0.013 | 0.396 ± 0.010 | 0.721 · 0.538 | 0.707 · 0.583 | 0.709 · 0.446 | 0.600 · 0.198 | 0.731 · 0.430 |
| **CNN + CBAM, mean pool** | 0.681 ± 0.023 | 0.414 ± 0.022 | 0.720 · 0.479 | 0.703 · 0.561 | 0.605 · 0.421 | 0.609 · 0.189 | 0.733 · 0.464 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **CNN + CBAM, attention pool** | 0.500 · 0.390 | 0.471 · 0.005 | 0.454 · 0.433 | 0.519 · 0.127 |
| **CNN + CBAM, mean pool** | 0.514 · 0.456 | 0.463 · 0.006 | 0.469 · 0.468 | 0.496 · 0.115 |
