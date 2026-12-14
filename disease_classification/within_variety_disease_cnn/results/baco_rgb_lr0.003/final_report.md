# Disease CNN: CNN, Baco, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN, attention pool** | 0.533 [0.505, 0.560] | 0.423 [0.399, 0.469] | 0.440 · 0.470 | 0.519 · 0.484 | 0.500 · 0.329 | 0.500 · 0.155 | 0.500 · 0.456 |
| **CNN, mean pool** | 0.568 [0.538, 0.597] | 0.467 [0.439, 0.520] | 0.500 · 0.496 | 0.454 · 0.489 | 0.500 · 0.436 | 0.512 · 0.207 | 0.500 · 0.460 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN, attention pool** | 0.501 [0.458, 0.547] | 0.580 [0.538, 0.642] | 0.557 · 0.766 | 0.500 · 0.666 | 0.392 · 0.503 | 0.500 · 0.666 | 0.479 · 0.477 |
| **CNN, mean pool** | 0.499 [0.453, 0.547] | 0.589 [0.547, 0.650] | 0.573 · 0.778 | 0.450 · 0.487 | 0.437 · 0.496 | 0.500 · 0.741 | 0.463 · 0.449 |
