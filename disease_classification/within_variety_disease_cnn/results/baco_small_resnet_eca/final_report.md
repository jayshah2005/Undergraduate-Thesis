# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + ECA, attention pool** | 0.521 ± 0.075 | 0.463 ± 0.040 | 0.498 · 0.583 | 0.499 · 0.568 | 0.508 · 0.449 | 0.500 · 0.286 | 0.502 · 0.515 |
| **small ResNet + ECA, mean pool** | 0.528 ± 0.052 | 0.495 ± 0.033 | 0.529 · 0.653 | 0.535 · 0.617 | 0.519 · 0.453 | 0.525 · 0.287 | 0.500 · 0.578 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.510 ± 0.028 | 0.560 ± 0.034 | 0.505 · 0.702 | 0.500 · 0.629 | 0.467 · 0.554 | 0.544 · 0.624 | 0.447 · 0.474 |
| **small ResNet + ECA, mean pool** | 0.510 ± 0.030 | 0.561 ± 0.027 | 0.487 · 0.687 | 0.538 · 0.630 | 0.484 · 0.541 | 0.496 · 0.643 | 0.463 · 0.503 |
