# Variety CNN: small ResNet + CBAM, attention pool, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `variety_classification/cnn/results/all_attention_small_resnet_cbam`.

**What finished.**

- small ResNet + CBAM, attention pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **small ResNet + CBAM, attention pool** | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] | 0.984 [0.982, 0.987] | 0.570 · 0.634 | 0.985 · 0.999 | 0.990 · 1.000 | 0.990 · 0.994 | 0.960 · 0.999 |
