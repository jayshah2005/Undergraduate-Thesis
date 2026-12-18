# Disease CNN: small ResNet + ECA, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.555 ± 0.027 | 0.533 ± 0.044 | 0.486 · 0.564 | 0.489 · 0.697 | 0.534 · 0.707 | 0.555 · 0.261 | 0.511 · 0.521 |
| **small ResNet + ECA, mean pool** | 0.548 ± 0.025 | 0.574 ± 0.023 | 0.497 · 0.647 | 0.499 · 0.642 | 0.519 · 0.709 | 0.503 · 0.280 | 0.521 · 0.531 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 | 0.484 | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet + ECA, attention pool** | 0.592 ± 0.024 | 0.492 ± 0.011 | 0.550 · 0.669 | 0.545 · 0.537 | 0.688 · 0.687 | 0.501 · 0.513 | 0.560 · 0.278 |
| **small ResNet + ECA, mean pool** | 0.579 ± 0.035 | 0.479 ± 0.030 | 0.543 · 0.675 | 0.545 · 0.533 | 0.684 · 0.742 | 0.508 · 0.521 | 0.578 · 0.266 |
