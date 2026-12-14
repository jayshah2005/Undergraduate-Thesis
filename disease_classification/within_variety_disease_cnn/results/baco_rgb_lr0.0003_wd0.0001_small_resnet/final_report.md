# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.412 [0.376, 0.449] | 0.386 [0.360, 0.436] | 0.376 · 0.476 | 0.500 · 0.573 | 0.500 · 0.498 | 0.412 · 0.204 | 0.500 · 0.463 |
| **small ResNet, mean pool** | 0.518 [0.481, 0.552] | 0.434 [0.396, 0.493] | 0.489 · 0.591 | 0.500 · 0.487 | 0.500 · 0.300 | 0.475 · 0.165 | 0.461 · 0.472 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.524 [0.479, 0.574] | 0.601 [0.554, 0.666] | 0.589 · 0.786 | 0.500 · 0.560 | 0.388 · 0.492 | 0.620 · 0.752 | 0.463 · 0.459 |
| **small ResNet, mean pool** | 0.550 [0.501, 0.602] | 0.625 [0.573, 0.693] | 0.613 · 0.790 | 0.495 · 0.648 | 0.388 · 0.484 | 0.680 · 0.753 | 0.548 · 0.492 |
