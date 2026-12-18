# Disease CNN: small ResNet, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet, attention pool** | 0.547 ± 0.037 | 0.482 ± 0.019 | 0.498 · 0.621 | 0.487 · 0.553 | 0.495 · 0.483 | 0.483 · 0.254 | 0.474 · 0.488 |
| **small ResNet, mean pool** | 0.534 ± 0.050 | 0.469 ± 0.038 | 0.526 · 0.635 | 0.501 · 0.574 | 0.488 · 0.370 | 0.495 · 0.202 | 0.503 · 0.492 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet, attention pool** | 0.505 ± 0.016 | 0.556 ± 0.029 | 0.516 · 0.691 | 0.485 · 0.612 | 0.465 · 0.511 | 0.516 · 0.599 | 0.446 · 0.482 |
| **small ResNet, mean pool** | 0.493 ± 0.029 | 0.539 ± 0.019 | 0.507 · 0.725 | 0.494 · 0.629 | 0.484 · 0.556 | 0.512 · 0.627 | 0.401 · 0.450 |
