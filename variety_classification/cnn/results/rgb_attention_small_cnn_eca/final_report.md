# Variety CNN: CNN + ECA, attention pool, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `variety_classification/cnn/results/rgb_attention_small_cnn_eca`.

**What finished.**

- CNN + ECA, attention pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] | 0.864 [0.848, 0.880] | 0.595 · 0.636 | 0.655 · 0.707 | 0.807 · 0.850 | 0.695 · 0.730 | 0.625 · 0.677 |
| **CNN + ECA, attention pool** | 0.916 [0.900, 0.931] | 0.972 [0.964, 0.980] | 0.989 [0.986, 0.992] | 0.815 · 0.901 | 0.940 · 0.988 | 0.980 · 0.999 | 0.945 · 0.984 | 0.900 · 0.991 |
