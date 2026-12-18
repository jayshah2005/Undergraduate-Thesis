# Disease CNN: CNN + CBAM, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.0001_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN + CBAM, attention pool** | 0.456 ± 0.038 | 0.411 ± 0.042 | 0.461 · 0.534 | 0.500 · 0.544 | 0.504 · 0.468 | 0.458 · 0.176 | 0.506 · 0.442 |
| **CNN + CBAM, mean pool** | 0.485 ± 0.062 | 0.416 ± 0.028 | 0.478 · 0.590 | 0.493 · 0.530 | 0.513 · 0.527 | 0.492 · 0.269 | 0.503 · 0.440 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + CBAM, attention pool** | 0.501 ± 0.017 | 0.575 ± 0.029 | 0.584 · 0.777 | 0.496 · 0.642 | 0.413 · 0.505 | 0.516 · 0.659 | 0.467 · 0.457 |
| **CNN + CBAM, mean pool** | 0.515 ± 0.021 | 0.586 ± 0.016 | 0.572 · 0.778 | 0.521 · 0.603 | 0.419 · 0.513 | 0.536 · 0.681 | 0.440 · 0.418 |
