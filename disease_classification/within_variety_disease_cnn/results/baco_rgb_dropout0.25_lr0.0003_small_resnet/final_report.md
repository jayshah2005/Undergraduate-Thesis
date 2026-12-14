# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_small_resnet`.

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
| **small ResNet, attention pool** | 0.488 [0.447, 0.529] | 0.407 [0.380, 0.456] | 0.401 · 0.466 | 0.519 · 0.590 | 0.500 · 0.529 | 0.438 · 0.180 | 0.437 · 0.378 |
| **small ResNet, mean pool** | 0.537 [0.507, 0.568] | 0.445 [0.421, 0.492] | 0.457 · 0.500 | 0.500 · 0.550 | 0.525 · 0.477 | 0.463 · 0.158 | 0.524 · 0.408 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.576 [0.527, 0.624] | 0.625 [0.572, 0.695] | 0.628 · 0.777 | 0.500 · 0.650 | 0.411 · 0.479 | 0.640 · 0.755 | 0.595 · 0.586 |
| **small ResNet, mean pool** | 0.522 [0.466, 0.581] | 0.618 [0.567, 0.687] | 0.616 · 0.783 | 0.406 · 0.577 | 0.427 · 0.488 | 0.640 · 0.752 | 0.463 · 0.479 |
