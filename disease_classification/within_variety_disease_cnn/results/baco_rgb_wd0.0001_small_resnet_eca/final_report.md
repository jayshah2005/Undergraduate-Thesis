# Disease CNN: small ResNet + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.0001_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.523 ± 0.072 | 0.475 ± 0.054 | 0.514 · 0.623 | 0.454 · 0.567 | 0.453 · 0.463 | 0.500 · 0.260 | 0.531 · 0.443 |
| **small ResNet + ECA, mean pool** | 0.527 ± 0.053 | 0.447 ± 0.070 | 0.453 · 0.599 | 0.465 · 0.533 | 0.464 · 0.447 | 0.475 · 0.388 | 0.520 · 0.455 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.528 ± 0.018 | 0.583 ± 0.018 | 0.551 · 0.792 | 0.514 · 0.620 | 0.389 · 0.499 | 0.616 · 0.766 | 0.480 · 0.440 |
| **small ResNet + ECA, mean pool** | 0.537 ± 0.028 | 0.610 ± 0.032 | 0.586 · 0.788 | 0.507 · 0.642 | 0.438 · 0.512 | 0.596 · 0.742 | 0.499 · 0.506 |
