# Disease CNN: small ResNet + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.570 ± 0.025 | 0.581 ± 0.039 | 0.476 · 0.611 | 0.521 · 0.682 | 0.511 · 0.704 | 0.528 · 0.264 | 0.572 · 0.529 |
| **small ResNet + ECA, mean pool** | 0.542 ± 0.035 | 0.557 ± 0.048 | 0.510 · 0.605 | 0.488 · 0.640 | 0.500 · 0.704 | 0.510 · 0.316 | 0.558 · 0.547 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + ECA, attention pool** | 0.570 ± 0.025 | 0.491 ± 0.026 | 0.539 · 0.688 | 0.550 · 0.522 | 0.631 · 0.622 | 0.505 · 0.514 | 0.573 · 0.272 |
| **small ResNet + ECA, mean pool** | 0.569 ± 0.032 | 0.504 ± 0.025 | 0.538 · 0.684 | 0.545 · 0.525 | 0.719 · 0.685 | 0.507 · 0.508 | 0.533 · 0.249 |
