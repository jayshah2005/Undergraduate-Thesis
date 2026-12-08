# Disease CNN: small ResNet, Chardonnay, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Chardonnay (122 + / 128 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.488 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] | 0.470 [0.400, 0.541] | 0.372 · 0.443 | 0.553 · 0.692 | 0.639 · 0.730 | 0.400 · 0.218 | 0.503 · 0.471 |
| **small ResNet, attention pool** | 0.566 [0.526, 0.602] | 0.567 [0.523, 0.620] | 0.581 [0.545, 0.615] | 0.495 · 0.608 | 0.500 · 0.723 | 0.500 · 0.643 | 0.500 · 0.237 | 0.579 · 0.549 |
| **small ResNet, mean pool** | 0.566 [0.527, 0.602] | 0.557 [0.516, 0.624] | 0.555 [0.519, 0.590] | 0.492 · 0.552 | 0.500 · 0.748 | 0.500 · 0.686 | 0.500 · 0.223 | 0.579 · 0.539 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.352 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.656 [0.589, 0.722] | 0.575 · 0.676 | 0.542 · 0.520 | 0.788 · 0.851 | 0.602 · 0.518 | 0.588 · 0.290 |
| **small ResNet, attention pool** | 0.626 [0.578, 0.673] | 0.490 [0.427, 0.575] | 0.609 [0.555, 0.658] | 0.588 · 0.689 | 0.558 · 0.502 | 0.801 · 0.760 | 0.500 · 0.529 | 0.550 · 0.273 |
| **small ResNet, mean pool** | 0.611 [0.560, 0.663] | 0.476 [0.412, 0.554] | 0.597 [0.543, 0.648] | 0.532 · 0.675 | 0.550 · 0.541 | 0.815 · 0.802 | 0.500 · 0.569 | 0.588 · 0.260 |
