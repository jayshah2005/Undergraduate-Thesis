# Disease CNN: CNN + ECA, Baco, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Baco (107 + / 141 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.431 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.427 | 0.406 | 0.517 · 0.644 | 0.479 · 0.553 | 0.375 · 0.389 | 0.363 · 0.184 | 0.511 · 0.506 |
| **CNN + ECA, attention pool** | 0.482 ± 0.087 | 0.436 ± 0.083 | 0.506 · 0.634 | 0.488 · 0.578 | 0.469 · 0.356 | 0.475 · 0.230 | 0.475 · 0.450 |
| **CNN + ECA, mean pool** | 0.451 ± 0.041 | 0.417 ± 0.043 | 0.496 · 0.629 | 0.487 · 0.586 | 0.484 · 0.369 | 0.500 · 0.292 | 0.497 · 0.491 |

## Red blotch, Baco (135 + / 113 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.544 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.559 | 0.548 | 0.484 · 0.751 | 0.448 · 0.621 | 0.542 · 0.580 | 0.700 · 0.785 | 0.495 · 0.428 |
| **CNN + ECA, attention pool** | 0.513 ± 0.009 | 0.588 ± 0.010 | 0.585 · 0.784 | 0.482 · 0.634 | 0.415 · 0.507 | 0.500 · 0.565 | 0.481 · 0.454 |
| **CNN + ECA, mean pool** | 0.509 ± 0.012 | 0.582 ± 0.037 | 0.562 · 0.790 | 0.513 · 0.625 | 0.419 · 0.496 | 0.528 · 0.568 | 0.449 · 0.458 |
