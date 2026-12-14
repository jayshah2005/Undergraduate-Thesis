# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet, attention pool** | 0.407 [0.373, 0.442] | 0.385 [0.360, 0.435] | 0.359 · 0.474 | 0.500 · 0.565 | 0.500 · 0.495 | 0.412 · 0.201 | 0.500 · 0.475 |
| **small ResNet, mean pool** | 0.525 [0.489, 0.559] | 0.435 [0.398, 0.497] | 0.489 · 0.591 | 0.500 · 0.519 | 0.500 · 0.300 | 0.500 · 0.162 | 0.461 · 0.471 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.513 [0.465, 0.562] | 0.602 [0.554, 0.667] | 0.573 · 0.789 | 0.500 · 0.555 | 0.388 · 0.491 | 0.600 · 0.746 | 0.444 · 0.463 |
| **small ResNet, mean pool** | 0.533 [0.486, 0.584] | 0.617 [0.566, 0.686] | 0.613 · 0.782 | 0.495 · 0.651 | 0.388 · 0.480 | 0.640 · 0.758 | 0.510 · 0.479 |
