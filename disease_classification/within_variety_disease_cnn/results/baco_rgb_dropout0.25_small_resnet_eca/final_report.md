# Disease CNN: small ResNet + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.518 ± 0.039 | 0.451 ± 0.051 | 0.504 · 0.620 | 0.500 · 0.565 | 0.545 · 0.486 | 0.478 · 0.270 | 0.468 · 0.430 |
| **small ResNet + ECA, mean pool** | 0.509 ± 0.033 | 0.444 ± 0.052 | 0.434 · 0.544 | 0.483 · 0.563 | 0.482 · 0.374 | 0.508 · 0.331 | 0.523 · 0.455 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.545 ± 0.015 | 0.588 ± 0.015 | 0.543 · 0.770 | 0.506 · 0.645 | 0.426 · 0.501 | 0.652 · 0.752 | 0.522 · 0.480 |
| **small ResNet + ECA, mean pool** | 0.537 ± 0.020 | 0.595 ± 0.021 | 0.615 · 0.787 | 0.525 · 0.642 | 0.438 · 0.500 | 0.572 · 0.715 | 0.503 · 0.459 |
