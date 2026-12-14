# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.0001_small_resnet`.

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
| **small ResNet, attention pool** | 0.588 [0.572, 0.601] | 0.491 [0.474, 0.527] | 0.500 · 0.502 | 0.463 · 0.580 | 0.500 · 0.420 | 0.487 · 0.164 | 0.500 · 0.483 |
| **small ResNet, mean pool** | 0.555 [0.539, 0.571] | 0.459 [0.438, 0.502] | 0.500 · 0.478 | 0.472 · 0.475 | 0.500 · 0.338 | 0.500 · 0.159 | 0.500 · 0.501 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.536 [0.487, 0.588] | 0.610 [0.562, 0.680] | 0.561 · 0.796 | 0.513 · 0.708 | 0.434 · 0.497 | 0.640 · 0.736 | 0.460 · 0.458 |
| **small ResNet, mean pool** | 0.539 [0.495, 0.584] | 0.612 [0.566, 0.677] | 0.589 · 0.786 | 0.500 · 0.605 | 0.437 · 0.487 | 0.600 · 0.774 | 0.530 · 0.422 |
