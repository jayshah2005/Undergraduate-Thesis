# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 | 0.482 | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **small ResNet + CBAM, attention pool** | 0.548 ± 0.011 | 0.556 ± 0.017 | 0.503 · 0.544 | 0.511 · 0.689 | 0.484 · 0.627 | 0.450 · 0.214 | 0.511 · 0.501 |
| **small ResNet + CBAM, mean pool** | 0.571 ± 0.017 | 0.569 ± 0.015 | 0.558 · 0.621 | 0.502 · 0.676 | 0.489 · 0.636 | 0.477 · 0.227 | 0.531 · 0.488 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 | 0.467 | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **small ResNet + CBAM, attention pool** | 0.528 ± 0.040 | 0.455 ± 0.026 | 0.525 · 0.671 | 0.537 · 0.534 | 0.522 · 0.562 | 0.517 · 0.425 | 0.537 · 0.252 |
| **small ResNet + CBAM, mean pool** | 0.560 ± 0.059 | 0.476 ± 0.031 | 0.525 · 0.673 | 0.545 · 0.543 | 0.664 · 0.800 | 0.519 · 0.414 | 0.535 · 0.252 |
