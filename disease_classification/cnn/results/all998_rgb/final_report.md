# Disease CNN: CNN, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998_rgb`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **CNN, attention pool** | 0.673 ± 0.016 | 0.407 ± 0.017 | 0.663 · 0.465 | 0.649 · 0.530 | 0.688 · 0.494 | 0.613 · 0.276 | 0.674 · 0.384 |
| **CNN, mean pool** | 0.679 ± 0.011 | 0.400 ± 0.015 | 0.703 · 0.481 | 0.658 · 0.506 | 0.723 · 0.502 | 0.629 · 0.317 | 0.638 · 0.383 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **CNN, attention pool** | 0.479 · 0.427 | 0.413 · 0.005 | 0.499 · 0.463 | 0.493 · 0.119 |
| **CNN, mean pool** | 0.462 · 0.402 | 0.429 · 0.005 | 0.488 · 0.462 | 0.515 · 0.127 |
