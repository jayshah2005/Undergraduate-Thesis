# Disease CNN: CNN, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.0003_wd0.0001`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN, attention pool** | 0.548 [0.508, 0.585] | 0.564 [0.522, 0.617] | 0.448 · 0.614 | 0.446 · 0.655 | 0.500 · 0.700 | 0.500 · 0.271 | 0.580 · 0.545 |
| **CNN, mean pool** | 0.561 [0.509, 0.610] | 0.591 [0.539, 0.654] | 0.535 · 0.632 | 0.480 · 0.724 | 0.472 · 0.661 | 0.487 · 0.266 | 0.613 · 0.523 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN, attention pool** | 0.567 [0.506, 0.626] | 0.473 [0.400, 0.558] | 0.542 · 0.685 | 0.542 · 0.526 | 0.668 · 0.710 | 0.535 · 0.556 | 0.537 · 0.263 |
| **CNN, mean pool** | 0.583 [0.522, 0.640] | 0.484 [0.413, 0.570] | 0.579 · 0.688 | 0.542 · 0.522 | 0.761 · 0.634 | 0.535 · 0.512 | 0.475 · 0.256 |
