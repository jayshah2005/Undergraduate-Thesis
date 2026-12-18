# Disease CNN: small ResNet, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet, attention pool** | 0.472 ± 0.042 | 0.102 ± 0.019 | 0.522 · 0.235 | 0.484 · 0.129 | 0.560 · 0.137 | 0.507 · 0.262 | 0.519 · 0.130 |
| **small ResNet, mean pool** | 0.481 ± 0.083 | 0.100 ± 0.016 | 0.571 · 0.166 | 0.439 · 0.128 | 0.581 · 0.092 | 0.513 · 0.206 | 0.460 · 0.076 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet, attention pool** | 0.514 ± 0.008 | 0.719 ± 0.011 | 0.598 · 0.855 | 0.515 · 0.685 | 0.542 · 0.853 | 0.537 · 0.621 | 0.513 · 0.744 |
| **small ResNet, mean pool** | 0.525 ± 0.030 | 0.739 ± 0.019 | 0.600 · 0.857 | 0.595 · 0.737 | 0.524 · 0.859 | 0.489 · 0.604 | 0.506 · 0.756 |
