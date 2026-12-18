# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet + CBAM, attention pool** | 0.474 ± 0.052 | 0.466 ± 0.065 | 0.486 · 0.610 | 0.500 · 0.560 | 0.499 · 0.486 | 0.425 · 0.223 | 0.489 · 0.463 |
| **small ResNet + CBAM, mean pool** | 0.487 ± 0.024 | 0.440 ± 0.037 | 0.485 · 0.600 | 0.500 · 0.570 | 0.481 · 0.385 | 0.492 · 0.262 | 0.485 · 0.414 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.510 ± 0.012 | 0.574 ± 0.024 | 0.592 · 0.774 | 0.500 · 0.655 | 0.409 · 0.507 | 0.532 · 0.548 | 0.471 · 0.457 |
| **small ResNet + CBAM, mean pool** | 0.522 ± 0.026 | 0.597 ± 0.017 | 0.587 · 0.779 | 0.499 · 0.636 | 0.436 · 0.512 | 0.524 · 0.628 | 0.493 · 0.497 |
