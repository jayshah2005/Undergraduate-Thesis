# Disease CNN: small ResNet, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **small ResNet, attention pool** | 0.547 [0.532, 0.562] | 0.454 [0.433, 0.499] | 0.500 · 0.484 | 0.500 · 0.470 | 0.500 · 0.460 | 0.500 · 0.157 | 0.500 · 0.549 |
| **small ResNet, mean pool** | 0.577 [0.556, 0.597] | 0.454 [0.437, 0.491] | 0.500 · 0.595 | 0.500 · 0.473 | 0.500 · 0.607 | 0.450 · 0.249 | 0.500 · 0.395 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **small ResNet, attention pool** | 0.525 [0.479, 0.574] | 0.612 [0.565, 0.676] | 0.573 · 0.793 | 0.500 · 0.725 | 0.411 · 0.497 | 0.600 · 0.727 | 0.484 · 0.489 |
| **small ResNet, mean pool** | 0.531 [0.486, 0.580] | 0.606 [0.557, 0.674] | 0.601 · 0.797 | 0.500 · 0.647 | 0.411 · 0.485 | 0.600 · 0.733 | 0.508 · 0.420 |
