# Disease CNN: small ResNet + CBAM, Baco, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.540 [0.498, 0.582] | 0.521 [0.477, 0.580] | 0.524 · 0.656 | 0.492 · 0.597 | 0.500 · 0.458 | 0.438 · 0.237 | 0.504 · 0.570 |
| **small ResNet + CBAM, mean pool** | 0.515 [0.477, 0.555] | 0.527 [0.481, 0.586] | 0.500 · 0.696 | 0.427 · 0.620 | 0.525 · 0.578 | 0.337 · 0.245 | 0.476 · 0.540 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + CBAM, attention pool** | 0.493 [0.453, 0.538] | 0.539 [0.506, 0.592] | 0.498 · 0.622 | 0.500 · 0.622 | 0.437 · 0.524 | 0.500 · 0.546 | 0.490 · 0.502 |
| **small ResNet + CBAM, mean pool** | 0.531 [0.484, 0.579] | 0.552 [0.510, 0.613] | 0.571 · 0.711 | 0.500 · 0.587 | 0.507 · 0.531 | 0.500 · 0.699 | 0.562 · 0.516 |
