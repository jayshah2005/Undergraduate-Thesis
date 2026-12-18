# Disease CNN: small ResNet + ECA, Vidal, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 | 0.115 | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **small ResNet + ECA, attention pool** | 0.471 ± 0.045 | 0.100 ± 0.014 | 0.526 · 0.245 | 0.452 · 0.124 | 0.555 · 0.096 | 0.501 · 0.269 | 0.540 · 0.056 |
| **small ResNet + ECA, mean pool** | 0.460 ± 0.032 | 0.103 ± 0.014 | 0.487 · 0.228 | 0.485 · 0.172 | 0.624 · 0.090 | 0.476 · 0.218 | 0.546 · 0.099 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 | 0.745 | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **small ResNet + ECA, attention pool** | 0.493 ± 0.018 | 0.712 ± 0.023 | 0.604 · 0.859 | 0.518 · 0.726 | 0.509 · 0.838 | 0.493 · 0.617 | 0.526 · 0.751 |
| **small ResNet + ECA, mean pool** | 0.550 ± 0.038 | 0.755 ± 0.009 | 0.634 · 0.905 | 0.589 · 0.752 | 0.529 · 0.868 | 0.532 · 0.618 | 0.563 · 0.771 |
