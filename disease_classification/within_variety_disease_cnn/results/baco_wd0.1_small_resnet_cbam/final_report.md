# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + CBAM, attention pool** | 0.555 [0.515, 0.594] | 0.505 [0.463, 0.567] | 0.513 · 0.634 | 0.501 · 0.668 | 0.500 · 0.398 | 0.488 · 0.196 | 0.500 · 0.457 |
| **small ResNet + CBAM, mean pool** | 0.457 [0.437, 0.477] | 0.487 [0.455, 0.533] | 0.500 · 0.687 | 0.500 · 0.540 | 0.500 · 0.554 | 0.350 · 0.192 | 0.500 · 0.581 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.511 [0.469, 0.554] | 0.563 [0.524, 0.626] | 0.514 · 0.636 | 0.500 · 0.620 | 0.437 · 0.485 | 0.500 · 0.626 | 0.474 · 0.515 |
| **small ResNet + CBAM, mean pool** | 0.476 [0.436, 0.518] | 0.534 [0.502, 0.588] | 0.483 · 0.739 | 0.500 · 0.622 | 0.437 · 0.502 | 0.500 · 0.687 | 0.433 · 0.456 |
