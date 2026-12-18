# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet, attention pool** | 0.527 ± 0.052 | 0.454 ± 0.058 | 0.456 · 0.566 | 0.511 · 0.559 | 0.499 · 0.457 | 0.435 · 0.200 | 0.524 · 0.418 |
| **small ResNet, mean pool** | 0.523 ± 0.057 | 0.454 ± 0.044 | 0.521 · 0.646 | 0.465 · 0.549 | 0.498 · 0.500 | 0.455 · 0.195 | 0.500 · 0.444 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.520 ± 0.020 | 0.576 ± 0.023 | 0.535 · 0.748 | 0.502 · 0.611 | 0.422 · 0.504 | 0.556 · 0.658 | 0.522 · 0.467 |
| **small ResNet, mean pool** | 0.542 ± 0.022 | 0.608 ± 0.014 | 0.581 · 0.791 | 0.518 · 0.650 | 0.444 · 0.508 | 0.612 · 0.726 | 0.514 · 0.483 |
