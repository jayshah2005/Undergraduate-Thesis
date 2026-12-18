# Disease CNN: small ResNet + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 | 0.498 | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet + ECA, attention pool** | 0.569 ± 0.016 | 0.556 ± 0.023 | 0.471 · 0.594 | 0.489 · 0.634 | 0.513 · 0.703 | 0.517 · 0.272 | 0.562 · 0.510 |
| **small ResNet + ECA, mean pool** | 0.554 ± 0.038 | 0.559 ± 0.055 | 0.508 · 0.610 | 0.489 · 0.647 | 0.522 · 0.713 | 0.555 · 0.313 | 0.500 · 0.529 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + ECA, attention pool** | 0.586 ± 0.020 | 0.492 ± 0.026 | 0.549 · 0.693 | 0.538 · 0.538 | 0.758 · 0.720 | 0.511 · 0.514 | 0.557 · 0.269 |
| **small ResNet + ECA, mean pool** | 0.595 ± 0.027 | 0.505 ± 0.017 | 0.522 · 0.671 | 0.555 · 0.523 | 0.749 · 0.694 | 0.508 · 0.523 | 0.540 · 0.259 |
