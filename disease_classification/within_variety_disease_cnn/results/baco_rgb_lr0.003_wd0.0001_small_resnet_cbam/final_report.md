# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.0001_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.479 ± 0.046 | 0.443 ± 0.046 | 0.469 · 0.582 | 0.489 · 0.571 | 0.501 · 0.417 | 0.472 · 0.194 | 0.522 · 0.519 |
| **small ResNet + CBAM, mean pool** | 0.484 ± 0.049 | 0.431 ± 0.027 | 0.456 · 0.552 | 0.476 · 0.573 | 0.471 · 0.346 | 0.508 · 0.191 | 0.519 · 0.452 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.512 ± 0.009 | 0.550 ± 0.021 | 0.539 · 0.741 | 0.504 · 0.605 | 0.425 · 0.503 | 0.500 · 0.484 | 0.478 · 0.453 |
| **small ResNet + CBAM, mean pool** | 0.514 ± 0.019 | 0.577 ± 0.029 | 0.602 · 0.785 | 0.510 · 0.618 | 0.421 · 0.497 | 0.532 · 0.620 | 0.456 · 0.442 |
