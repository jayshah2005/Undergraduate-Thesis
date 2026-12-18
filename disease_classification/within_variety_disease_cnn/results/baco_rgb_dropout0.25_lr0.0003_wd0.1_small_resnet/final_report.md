# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet, attention pool** | 0.488 ± 0.034 | 0.415 ± 0.026 | 0.400 · 0.508 | 0.496 · 0.588 | 0.510 · 0.425 | 0.485 · 0.280 | 0.500 · 0.417 |
| **small ResNet, mean pool** | 0.526 ± 0.023 | 0.456 ± 0.036 | 0.485 · 0.599 | 0.507 · 0.543 | 0.510 · 0.496 | 0.513 · 0.264 | 0.519 · 0.446 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.547 ± 0.006 | 0.611 ± 0.032 | 0.601 · 0.759 | 0.469 · 0.617 | 0.404 · 0.492 | 0.596 · 0.746 | 0.568 · 0.532 |
| **small ResNet, mean pool** | 0.527 ± 0.014 | 0.600 ± 0.025 | 0.558 · 0.746 | 0.482 · 0.608 | 0.413 · 0.495 | 0.604 · 0.690 | 0.503 · 0.492 |
