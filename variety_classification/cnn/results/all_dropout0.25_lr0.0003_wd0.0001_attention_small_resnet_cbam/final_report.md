# Variety CNN: small ResNet + CBAM, attention pool, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_cbam`.

**What finished.**

- small ResNet + CBAM, attention pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **small ResNet + CBAM, attention pool** | 0.915 [0.905, 0.924] | 0.970 [0.966, 0.973] | 0.625 · 0.654 | 0.980 · 1.000 | 0.995 · 1.000 | 0.995 · 0.998 | 0.980 · 1.000 |
