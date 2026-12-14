# Variety CNN: CNN, mean pool, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `variety_classification/cnn/results/rgb_dropout0.25_lr0.0003_wd0.0001`.

**What finished.**

- CNN, mean pool: 5 seeds × 5 folds

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] | 0.595 · 0.636 | 0.655 · 0.707 | 0.807 · 0.850 | 0.695 · 0.730 | 0.625 · 0.677 |
| **CNN, mean pool** | 0.912 [0.898, 0.926] | 0.971 [0.964, 0.978] | 0.720 · 0.785 | 0.900 · 0.987 | 0.985 · 1.000 | 0.985 · 0.999 | 0.970 · 0.999 |
