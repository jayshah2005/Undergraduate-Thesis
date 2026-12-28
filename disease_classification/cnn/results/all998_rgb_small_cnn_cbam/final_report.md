# Disease CNN: CNN + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998_rgb_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **CNN + CBAM, attention pool** | 0.689 ± 0.016 | 0.385 ± 0.006 | 0.683 · 0.492 | 0.700 · 0.572 | 0.700 · 0.487 | 0.605 · 0.219 | 0.714 · 0.430 |
| **CNN + CBAM, mean pool** | 0.680 ± 0.012 | 0.387 ± 0.031 | 0.681 · 0.476 | 0.661 · 0.511 | 0.691 · 0.472 | 0.612 · 0.227 | 0.708 · 0.410 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **CNN + CBAM, attention pool** | 0.500 · 0.387 | 0.449 · 0.006 | 0.476 · 0.432 | 0.475 · 0.115 |
| **CNN + CBAM, mean pool** | 0.462 · 0.376 | 0.445 · 0.005 | 0.488 · 0.446 | 0.511 · 0.120 |
