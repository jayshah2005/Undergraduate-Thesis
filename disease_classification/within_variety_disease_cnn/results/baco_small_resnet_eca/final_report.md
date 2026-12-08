# Disease CNN: small ResNet + ECA, Baco, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.468 [0.402, 0.538] | 0.463 · 0.636 | 0.490 · 0.568 | 0.432 · 0.494 | 0.375 · 0.188 | 0.536 · 0.449 |
| **small ResNet + ECA, attention pool** | 0.565 [0.543, 0.586] | 0.486 [0.462, 0.530] | 0.564 [0.547, 0.580] | 0.554 · 0.545 | 0.494 · 0.550 | 0.500 · 0.414 | 0.500 · 0.256 | 0.500 · 0.545 |
| **small ResNet + ECA, mean pool** | 0.559 [0.517, 0.601] | 0.493 [0.463, 0.536] | 0.550 [0.520, 0.581] | 0.502 · 0.667 | 0.542 · 0.582 | 0.500 · 0.509 | 0.500 · 0.256 | 0.500 · 0.596 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.526 [0.453, 0.595] | 0.521 · 0.756 | 0.490 · 0.611 | 0.523 · 0.524 | 0.620 · 0.705 | 0.524 · 0.464 |
| **small ResNet + ECA, attention pool** | 0.489 [0.440, 0.538] | 0.550 [0.512, 0.611] | 0.498 [0.444, 0.556] | 0.481 · 0.686 | 0.485 · 0.645 | 0.472 · 0.558 | 0.500 · 0.707 | 0.381 · 0.449 |
| **small ResNet + ECA, mean pool** | 0.509 [0.457, 0.559] | 0.562 [0.519, 0.633] | 0.522 [0.463, 0.584] | 0.486 · 0.692 | 0.528 · 0.652 | 0.453 · 0.519 | 0.500 · 0.699 | 0.479 · 0.481 |
