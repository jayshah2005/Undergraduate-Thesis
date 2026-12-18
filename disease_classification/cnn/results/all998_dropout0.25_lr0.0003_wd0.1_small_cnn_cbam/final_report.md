# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_dropout0.25_lr0.0003_wd0.1_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **CNN + CBAM, attention pool** | 0.685 ± 0.020 | 0.409 ± 0.037 | 0.710 · 0.507 | 0.743 · 0.578 | 0.606 · 0.451 | 0.607 · 0.185 | 0.737 · 0.433 |
| **CNN + CBAM, mean pool** | 0.700 ± 0.021 | 0.428 ± 0.011 | 0.736 · 0.518 | 0.711 · 0.531 | 0.690 · 0.541 | 0.611 · 0.195 | 0.723 · 0.463 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **CNN + CBAM, attention pool** | 0.506 · 0.418 | 0.480 · 0.004 | 0.449 · 0.469 | 0.500 · 0.123 |
| **CNN + CBAM, mean pool** | 0.504 · 0.480 | 0.463 · 0.005 | 0.492 · 0.471 | 0.505 · 0.120 |
