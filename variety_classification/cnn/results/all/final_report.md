# Variety CNN: CNN, mean pool, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `variety_classification/cnn/results/all`.

**What finished.**

- CNN, mean pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **CNN, mean pool** | 0.879 ± 0.015 | 0.949 ± 0.021 | 0.568 · 0.670 | 0.953 · 0.992 | 0.979 · 0.997 | 0.968 · 0.985 | 0.926 · 0.981 |
