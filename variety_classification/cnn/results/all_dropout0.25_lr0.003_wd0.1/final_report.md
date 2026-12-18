# Variety CNN: CNN, mean pool, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1`.

**What finished.**

- CNN, mean pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **CNN, mean pool** | 0.850 ± 0.029 | 0.896 ± 0.026 | 0.522 · 0.644 | 0.920 · 0.976 | 0.978 · 0.997 | 0.904 · 0.954 | 0.927 · 0.996 |
