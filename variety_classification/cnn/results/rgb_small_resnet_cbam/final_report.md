# Variety CNN: small ResNet + CBAM, mean pool, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `variety_classification/cnn/results/rgb_small_resnet_cbam`.

**What finished.**

- small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.675 | 0.693 | 0.595 · 0.636 | 0.655 · 0.707 | 0.807 · 0.850 | 0.695 · 0.730 | 0.625 · 0.677 |
| **small ResNet + CBAM, mean pool** | 0.882 ± 0.028 | 0.951 ± 0.019 | 0.795 · 0.848 | 0.897 · 0.980 | 0.957 · 0.996 | 0.885 · 0.966 | 0.876 · 0.969 |
