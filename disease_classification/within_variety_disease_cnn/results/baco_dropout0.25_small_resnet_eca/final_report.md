# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_small_resnet_eca`.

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
| **small ResNet + ECA, attention pool** | 0.551 [0.525, 0.580] | 0.515 [0.481, 0.559] | 0.500 · 0.541 | 0.387 · 0.538 | 0.500 · 0.554 | 0.500 · 0.223 | 0.500 · 0.639 |
| **small ResNet + ECA, mean pool** | 0.555 [0.513, 0.595] | 0.506 [0.462, 0.571] | 0.475 · 0.653 | 0.539 · 0.680 | 0.500 · 0.500 | 0.500 · 0.227 | 0.476 · 0.474 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.507 [0.459, 0.553] | 0.571 [0.530, 0.630] | 0.554 · 0.699 | 0.422 · 0.583 | 0.500 · 0.503 | 0.500 · 0.699 | 0.482 · 0.485 |
| **small ResNet + ECA, mean pool** | 0.510 [0.469, 0.554] | 0.543 [0.509, 0.593] | 0.587 · 0.711 | 0.446 · 0.587 | 0.509 · 0.498 | 0.540 · 0.692 | 0.450 · 0.476 |
