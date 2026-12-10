# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + ECA, attention pool** | 0.556 [0.537, 0.577] | 0.488 [0.452, 0.545] | 0.500 · 0.591 | 0.469 · 0.533 | 0.500 · 0.617 | 0.500 · 0.264 | 0.500 · 0.503 |
| **small ResNet + ECA, mean pool** | 0.548 [0.522, 0.573] | 0.489 [0.461, 0.535] | 0.509 · 0.686 | 0.500 · 0.639 | 0.500 · 0.503 | 0.537 · 0.246 | 0.500 · 0.540 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.550 [0.502, 0.599] | 0.590 [0.547, 0.650] | 0.500 · 0.766 | 0.489 · 0.628 | 0.524 · 0.549 | 0.660 · 0.687 | 0.450 · 0.466 |
| **small ResNet + ECA, mean pool** | 0.485 [0.441, 0.529] | 0.560 [0.521, 0.620] | 0.502 · 0.745 | 0.481 · 0.605 | 0.460 · 0.512 | 0.500 · 0.580 | 0.431 · 0.466 |
