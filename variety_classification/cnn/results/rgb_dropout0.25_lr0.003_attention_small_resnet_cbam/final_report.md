# Variety CNN: small ResNet + CBAM, attention pool, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `variety_classification/cnn/results/rgb_dropout0.25_lr0.003_attention_small_resnet_cbam`.

**What finished.**

- small ResNet + CBAM, attention pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.675 | 0.693 | 0.595 · 0.636 | 0.655 · 0.707 | 0.807 · 0.850 | 0.695 · 0.730 | 0.625 · 0.677 |
| **small ResNet + CBAM, attention pool** | 0.891 ± 0.019 | 0.953 ± 0.004 | 0.819 · 0.888 | 0.898 · 0.966 | 0.960 · 0.994 | 0.912 · 0.974 | 0.865 · 0.979 |
