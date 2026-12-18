# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet + CBAM, attention pool** | 0.500 ± 0.077 | 0.437 ± 0.054 | 0.497 · 0.611 | 0.511 · 0.574 | 0.489 · 0.349 | 0.430 · 0.216 | 0.528 · 0.447 |
| **small ResNet + CBAM, mean pool** | 0.491 ± 0.060 | 0.448 ± 0.054 | 0.506 · 0.604 | 0.493 · 0.539 | 0.513 · 0.517 | 0.485 · 0.296 | 0.536 · 0.444 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.525 ± 0.018 | 0.576 ± 0.014 | 0.581 · 0.771 | 0.514 · 0.646 | 0.417 · 0.508 | 0.560 · 0.568 | 0.484 · 0.486 |
| **small ResNet + CBAM, mean pool** | 0.520 ± 0.023 | 0.594 ± 0.022 | 0.565 · 0.781 | 0.500 · 0.594 | 0.431 · 0.516 | 0.532 · 0.605 | 0.506 · 0.483 |
