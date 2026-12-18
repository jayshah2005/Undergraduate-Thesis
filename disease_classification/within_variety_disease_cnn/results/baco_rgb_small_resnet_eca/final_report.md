# Disease CNN: small ResNet + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet + ECA, attention pool** | 0.531 ± 0.059 | 0.480 ± 0.046 | 0.520 · 0.621 | 0.482 · 0.583 | 0.486 · 0.481 | 0.493 · 0.259 | 0.521 · 0.432 |
| **small ResNet + ECA, mean pool** | 0.534 ± 0.055 | 0.448 ± 0.062 | 0.451 · 0.599 | 0.472 · 0.530 | 0.464 · 0.455 | 0.490 · 0.390 | 0.538 · 0.463 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.531 ± 0.016 | 0.580 ± 0.017 | 0.569 · 0.787 | 0.519 · 0.624 | 0.392 · 0.499 | 0.628 · 0.766 | 0.470 · 0.433 |
| **small ResNet + ECA, mean pool** | 0.540 ± 0.041 | 0.608 ± 0.039 | 0.595 · 0.788 | 0.517 · 0.645 | 0.435 · 0.512 | 0.604 · 0.741 | 0.491 · 0.500 |
