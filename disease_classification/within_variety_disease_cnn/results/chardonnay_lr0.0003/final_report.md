# Disease CNN: CNN, Chardonnay, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.481 · 0.526 | 0.511 · 0.695 | 0.653 · 0.750 | 0.375 · 0.148 | 0.624 · 0.509 |
| **CNN, attention pool** | 0.550 [0.519, 0.578] | 0.576 [0.542, 0.616] | 0.522 · 0.562 | 0.500 · 0.715 | 0.471 · 0.608 | 0.425 · 0.182 | 0.601 · 0.478 |
| **CNN, mean pool** | 0.564 [0.536, 0.595] | 0.579 [0.550, 0.616] | 0.522 · 0.615 | 0.500 · 0.698 | 0.471 · 0.639 | 0.487 · 0.214 | 0.531 · 0.520 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.494 · 0.677 | 0.450 · 0.512 | 0.790 · 0.831 | 0.507 · 0.435 | 0.700 · 0.303 |
| **CNN, attention pool** | 0.529 [0.477, 0.576] | 0.476 [0.406, 0.553] | 0.494 · 0.670 | 0.567 · 0.517 | 0.749 · 0.786 | 0.526 · 0.359 | 0.412 · 0.249 |
| **CNN, mean pool** | 0.569 [0.517, 0.618] | 0.472 [0.404, 0.549] | 0.492 · 0.687 | 0.592 · 0.532 | 0.525 · 0.308 | 0.494 · 0.392 | 0.550 · 0.258 |
