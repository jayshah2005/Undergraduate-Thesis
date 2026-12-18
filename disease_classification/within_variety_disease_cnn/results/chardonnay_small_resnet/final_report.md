# Disease CNN: small ResNet, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet, attention pool** | 0.553 ± 0.028 | 0.565 ± 0.027 | 0.520 · 0.673 | 0.489 · 0.682 | 0.492 · 0.621 | 0.465 · 0.167 | 0.526 · 0.484 |
| **small ResNet, mean pool** | 0.555 ± 0.018 | 0.571 ± 0.011 | 0.535 · 0.688 | 0.524 · 0.721 | 0.501 · 0.698 | 0.443 · 0.226 | 0.552 · 0.517 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet, attention pool** | 0.556 ± 0.031 | 0.439 ± 0.044 | 0.556 · 0.688 | 0.542 · 0.545 | 0.691 · 0.770 | 0.485 · 0.395 | 0.520 · 0.285 |
| **small ResNet, mean pool** | 0.561 ± 0.019 | 0.479 ± 0.023 | 0.544 · 0.673 | 0.593 · 0.579 | 0.596 · 0.589 | 0.511 · 0.374 | 0.547 · 0.255 |
