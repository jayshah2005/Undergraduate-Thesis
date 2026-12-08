# Variety CNN: small ResNet + ECA, mean pool, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `variety_classification/cnn/results/rgb_small_resnet_eca`.

**What finished.**

- small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] | 0.864 [0.848, 0.880] | 0.595 · 0.636 | 0.655 · 0.707 | 0.807 · 0.850 | 0.695 · 0.730 | 0.625 · 0.677 |
| **small ResNet + ECA, mean pool** | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] | 0.991 [0.987, 0.993] | 0.750 · 0.850 | 0.945 · 0.993 | 0.970 · 0.998 | 0.955 · 0.995 | 0.975 · 1.000 |
