# Variety CNN: CNN + ECA, attention pool, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `variety_classification/cnn/results/all_attention_small_cnn_eca`.

**What finished.**

- CNN + ECA, attention pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 | 0.963 | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **CNN + ECA, attention pool** | 0.869 ± 0.022 | 0.945 ± 0.019 | 0.586 · 0.664 | 0.969 · 0.996 | 0.989 · 0.999 | 0.893 · 0.976 | 0.911 · 0.991 |
