# Disease CNN: small ResNet + CBAM, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.518 ± 0.064 | 0.436 ± 0.017 | 0.448 · 0.533 | 0.490 · 0.579 | 0.527 · 0.472 | 0.495 · 0.191 | 0.568 · 0.503 |
| **small ResNet + CBAM, mean pool** | 0.490 ± 0.059 | 0.444 ± 0.054 | 0.480 · 0.585 | 0.499 · 0.600 | 0.493 · 0.476 | 0.450 · 0.264 | 0.490 · 0.452 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.522 ± 0.023 | 0.574 ± 0.011 | 0.559 · 0.770 | 0.500 · 0.622 | 0.435 · 0.506 | 0.556 · 0.588 | 0.494 · 0.460 |
| **small ResNet + CBAM, mean pool** | 0.507 ± 0.008 | 0.582 ± 0.010 | 0.601 · 0.776 | 0.508 · 0.632 | 0.426 · 0.507 | 0.492 · 0.566 | 0.463 · 0.456 |
