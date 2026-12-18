# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 | 0.424 | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + CBAM, attention pool** | 0.554 ± 0.056 | 0.494 ± 0.024 | 0.530 · 0.651 | 0.488 · 0.540 | 0.498 · 0.435 | 0.505 · 0.197 | 0.503 · 0.550 |
| **small ResNet + CBAM, mean pool** | 0.541 ± 0.039 | 0.505 ± 0.018 | 0.510 · 0.663 | 0.490 · 0.549 | 0.505 · 0.479 | 0.485 · 0.199 | 0.499 · 0.541 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 | 0.547 | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.503 ± 0.022 | 0.559 ± 0.040 | 0.504 · 0.699 | 0.523 · 0.603 | 0.466 · 0.528 | 0.520 · 0.586 | 0.425 · 0.463 |
| **small ResNet + CBAM, mean pool** | 0.498 ± 0.020 | 0.558 ± 0.025 | 0.517 · 0.759 | 0.500 · 0.610 | 0.479 · 0.541 | 0.520 · 0.595 | 0.453 · 0.520 |
