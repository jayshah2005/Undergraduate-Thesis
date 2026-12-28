# Disease CNN: small ResNet, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998_rgb_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **small ResNet, attention pool** | 0.684 ± 0.012 | 0.396 ± 0.032 | 0.666 · 0.457 | 0.645 · 0.538 | 0.739 · 0.543 | 0.618 · 0.257 | 0.709 · 0.406 |
| **small ResNet, mean pool** | 0.686 ± 0.009 | 0.399 ± 0.024 | 0.702 · 0.465 | 0.655 · 0.543 | 0.720 · 0.538 | 0.611 · 0.278 | 0.683 · 0.392 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **small ResNet, attention pool** | 0.483 · 0.405 | 0.414 · 0.005 | 0.488 · 0.452 | 0.499 · 0.129 |
| **small ResNet, mean pool** | 0.460 · 0.393 | 0.430 · 0.005 | 0.510 · 0.461 | 0.533 · 0.128 |
