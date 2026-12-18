# Disease CNN: small ResNet + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet + ECA, attention pool** | 0.541 ± 0.030 | 0.540 ± 0.030 | 0.487 · 0.603 | 0.475 · 0.638 | 0.501 · 0.680 | 0.492 · 0.230 | 0.532 · 0.517 |
| **small ResNet + ECA, mean pool** | 0.545 ± 0.024 | 0.543 ± 0.020 | 0.512 · 0.578 | 0.514 · 0.664 | 0.516 · 0.694 | 0.503 · 0.267 | 0.487 · 0.539 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + ECA, attention pool** | 0.575 ± 0.037 | 0.472 ± 0.038 | 0.528 · 0.658 | 0.525 · 0.527 | 0.778 · 0.767 | 0.507 · 0.539 | 0.583 · 0.280 |
| **small ResNet + ECA, mean pool** | 0.581 ± 0.027 | 0.497 ± 0.024 | 0.533 · 0.688 | 0.545 · 0.525 | 0.726 · 0.743 | 0.511 · 0.507 | 0.562 · 0.260 |
