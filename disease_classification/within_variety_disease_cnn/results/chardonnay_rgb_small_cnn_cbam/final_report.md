# Disease CNN: CNN + CBAM, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] | 0.470 [0.400, 0.541] | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **CNN + CBAM, attention pool** | 0.540 [0.492, 0.589] | 0.504 [0.467, 0.562] | 0.530 [0.474, 0.587] | 0.464 · 0.453 | 0.531 · 0.718 | 0.471 · 0.620 | 0.450 · 0.238 | 0.654 · 0.578 |
| **CNN + CBAM, mean pool** | 0.551 [0.499, 0.598] | 0.510 [0.472, 0.568] | 0.537 [0.487, 0.586] | 0.501 · 0.466 | 0.551 · 0.715 | 0.456 · 0.595 | 0.525 · 0.236 | 0.572 · 0.538 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.656 [0.589, 0.722] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **CNN + CBAM, attention pool** | 0.597 [0.540, 0.651] | 0.494 [0.422, 0.581] | 0.614 [0.548, 0.676] | 0.538 · 0.692 | 0.558 · 0.521 | 0.727 · 0.667 | 0.520 · 0.458 | 0.537 · 0.283 |
| **CNN + CBAM, mean pool** | 0.611 [0.555, 0.667] | 0.479 [0.409, 0.563] | 0.599 [0.532, 0.661] | 0.585 · 0.694 | 0.558 · 0.529 | 0.801 · 0.683 | 0.579 · 0.521 | 0.525 · 0.284 |
