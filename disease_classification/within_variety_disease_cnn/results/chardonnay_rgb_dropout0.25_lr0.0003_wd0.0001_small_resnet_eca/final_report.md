# Disease CNN: small ResNet + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.0003_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.560 ± 0.023 | 0.572 ± 0.038 | 0.480 · 0.577 | 0.529 · 0.666 | 0.502 · 0.689 | 0.505 · 0.280 | 0.554 · 0.533 |
| **small ResNet + ECA, mean pool** | 0.554 ± 0.033 | 0.573 ± 0.030 | 0.495 · 0.640 | 0.496 · 0.692 | 0.507 · 0.684 | 0.500 · 0.270 | 0.565 · 0.560 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + ECA, attention pool** | 0.583 ± 0.019 | 0.477 ± 0.024 | 0.558 · 0.677 | 0.550 · 0.533 | 0.713 · 0.715 | 0.516 · 0.504 | 0.515 · 0.250 |
| **small ResNet + ECA, mean pool** | 0.572 ± 0.023 | 0.484 ± 0.027 | 0.554 · 0.670 | 0.535 · 0.526 | 0.645 · 0.635 | 0.522 · 0.490 | 0.568 · 0.254 |
