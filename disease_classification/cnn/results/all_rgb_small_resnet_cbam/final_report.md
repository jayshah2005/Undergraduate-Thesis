# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all_rgb_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (RGB)* | 0.573 [0.546, 0.599] | 0.427 [0.401, 0.464] | 0.622 [0.595, 0.647] | 0.545 · 0.447 | 0.599 · 0.598 | 0.630 · 0.612 | 0.567 · 0.297 | 0.583 · 0.410 |
| **small ResNet + CBAM, attention pool** | 0.611 [0.587, 0.635] | 0.393 [0.374, 0.424] | 0.612 [0.588, 0.635] | 0.606 · 0.470 | 0.642 · 0.605 | 0.644 · 0.524 | 0.518 · 0.209 | 0.622 · 0.413 |
| **small ResNet + CBAM, mean pool** | 0.591 [0.564, 0.616] | 0.392 [0.372, 0.422] | 0.602 [0.579, 0.626] | 0.586 · 0.455 | 0.629 · 0.571 | 0.611 · 0.499 | 0.514 · 0.235 | 0.610 · 0.423 |

**Per variety** (BA · AUPRC)

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.458 · 0.412 | 0.445 · 0.468 | 0.497 · 0.117 |
| **small ResNet + CBAM, attention pool** | 0.474 · 0.372 | 0.445 · 0.443 | 0.495 · 0.110 |
| **small ResNet + CBAM, mean pool** | 0.433 · 0.369 | 0.425 · 0.429 | 0.516 · 0.121 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.683 [0.660, 0.706] | 0.618 · 0.826 | 0.648 · 0.788 | 0.729 · 0.890 | 0.633 · 0.756 | 0.614 · 0.710 |
| **small ResNet + CBAM, attention pool** | 0.681 [0.664, 0.699] | 0.841 [0.831, 0.852] | 0.755 [0.741, 0.770] | 0.667 · 0.885 | 0.659 · 0.837 | 0.730 · 0.909 | 0.631 · 0.754 | 0.731 · 0.857 |
| **small ResNet + CBAM, mean pool** | 0.667 [0.648, 0.684] | 0.837 [0.826, 0.849] | 0.747 [0.733, 0.762] | 0.631 · 0.882 | 0.654 · 0.834 | 0.692 · 0.902 | 0.637 · 0.757 | 0.705 · 0.855 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.478 · 0.501 | 0.542 · 0.956 | 0.542 · 0.515 | 0.536 · 0.750 |
| **small ResNet + CBAM, attention pool** | 0.499 · 0.543 | 0.551 · 0.948 | 0.525 · 0.516 | 0.523 · 0.748 |
| **small ResNet + CBAM, mean pool** | 0.498 · 0.565 | 0.504 · 0.949 | 0.536 · 0.475 | 0.478 · 0.721 |
