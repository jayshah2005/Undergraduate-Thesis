# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet`.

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
| **small ResNet, attention pool** | 0.530 ± 0.041 | 0.484 ± 0.025 | 0.500 · 0.511 | 0.501 · 0.567 | 0.481 · 0.539 | 0.440 · 0.283 | 0.506 · 0.454 |
| **small ResNet, mean pool** | 0.517 ± 0.040 | 0.460 ± 0.015 | 0.479 · 0.528 | 0.445 · 0.547 | 0.524 · 0.467 | 0.508 · 0.257 | 0.520 · 0.464 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.529 ± 0.029 | 0.592 ± 0.039 | 0.569 · 0.780 | 0.519 · 0.637 | 0.419 · 0.500 | 0.568 · 0.737 | 0.476 · 0.463 |
| **small ResNet, mean pool** | 0.545 ± 0.016 | 0.613 ± 0.020 | 0.592 · 0.790 | 0.507 · 0.638 | 0.434 · 0.511 | 0.608 · 0.763 | 0.510 · 0.495 |
