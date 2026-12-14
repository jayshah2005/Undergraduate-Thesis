# Variety CNN: CNN + CBAM, attention pool, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `variety_classification/cnn/results/all_lr0.003_attention_small_cnn_cbam`.

**What finished.**

- CNN + CBAM, attention pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **CNN + CBAM, attention pool** | 0.899 [0.887, 0.910] | 0.957 [0.950, 0.963] | 0.630 · 0.657 | 0.985 · 1.000 | 0.980 · 0.998 | 0.960 · 0.997 | 0.940 · 0.998 |
