# Variety CNN: CNN, attention pool, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `variety_classification/cnn/results/all_attention`.

**What finished.**

- CNN, attention pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **CNN, attention pool** | 0.885 [0.873, 0.897] | 0.965 [0.960, 0.970] | 0.986 [0.983, 0.988] | 0.570 · 0.662 | 0.965 · 0.998 | 0.995 · 1.000 | 0.985 · 0.989 | 0.910 · 0.999 |
